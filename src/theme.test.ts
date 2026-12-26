/// <reference lib="dom" />
/// <reference lib="dom.iterable" />
// Draws cells with media/hossam-notebook.css in real browser engines, without a
// window: npx playwright-core install chromium firefox webkit, then npm run test:theme
import * as assert from 'node:assert/strict';
import * as fs from 'node:fs';
import { after, before, test } from 'node:test';
import { Browser, chromium, firefox, webkit } from 'playwright-core';

const css = fs.readFileSync('media/hossam-notebook.css', 'utf-8');

// The rules of VS Code's own cell stylesheet (extensions/markdown-language-features/
// notebook/index.ts) that compete with the theme.
const VSCODE_CSS = `
  div { width: 100%; }
  *:first-child { margin-top: 0px; }
  #preview > *:last-child { margin-bottom: 0; padding-bottom: 0; }
  table > thead > tr > th { text-align: left; }
  code { font-family: EditorFont; }
  pre code { line-height: 1.357em; white-space: pre-wrap; }`;

const engines = { chromium, firefox, webkit };
const browsers: Record<string, Browser> = {};

before(async () => {
  for (const [name, engine] of Object.entries(engines)) {
    browsers[name] = await engine.launch();
  }
});
after(() => Promise.all(Object.values(browsers).map((browser) => browser.close())));

interface Page {
  bodyClass?: string;
  background?: string;
  width?: number;
}

// Runs check in the page with the root of one rendered cell, once per engine.
function cell<T>(name: string, html: string, { bodyClass = 'vscode-light', background = '#fff', width = 760 }: Page, check: (root: ShadowRoot) => T, verify: (result: T) => void): void {
  for (const engine of Object.keys(engines)) {
    test(`${name} (${engine})`, async () => {
      const page = await browsers[engine].newPage({ viewport: { width, height: 600 } });
      try {
        await page.setContent(
          `<!DOCTYPE html><style>body { margin: 0; background: ${background} } #cell { overflow: hidden; font-size: 16px }</style><style>${css}</style><body class="${bodyClass}"><div id="cell"></div>`
        );
        await page.evaluate(
          ([styles, content]) => {
            document.getElementById('cell')!.attachShadow({ mode: 'open' }).innerHTML = `${styles}<div id="preview">${content}</div>`;
          },
          [`<style>${VSCODE_CSS}</style><style>${css}</style>`, html]
        );
        verify((await page.evaluate(`(${check})(document.getElementById('cell').shadowRoot)`)) as T);
      } finally {
        await page.close();
      }
    });
  }
}

type Rgb = [number, number, number];

function contrast(a: Rgb, b: Rgb): number {
  const light = (rgb: Rgb): number => {
    const [r, g, b] = rgb.map((v) => (v / 255 <= 0.03928 ? v / 255 / 12.92 : ((v / 255 + 0.055) / 1.055) ** 2.4));
    return 0.2126 * r + 0.7152 * g + 0.0722 * b;
  };
  const [high, low] = [light(a), light(b)].sort((x, y) => y - x);
  return (high + 0.05) / (low + 0.05);
}

// A CSS colour laid over an opaque background.
function over(color: string, background: Rgb): Rgb {
  const [r, g, b, alpha = 1] = color.match(/[\d.]+/g)!.map(Number);
  return [r, g, b].map((v, i) => v * alpha + background[i] * (1 - alpha)) as Rgb;
}

const DARK = [
  ['Dark 2026', '#121314'],
  ['Dark Modern', '#1f1f1f'],
  ['Monokai', '#272822'],
] as const;

for (const [theme, background] of DARK) {
  cell(
    `text, table lines and header show on ${theme}`,
    '<p>글자</p><table><thead><tr><th>a</th></tr></thead><tbody><tr><td>1</td></tr></tbody></table>',
    { bodyClass: 'vscode-dark', background },
    (root) => ({
      text: getComputedStyle(root.querySelector('p')!).color,
      line: getComputedStyle(root.querySelector('td')!).borderTopColor,
      header: getComputedStyle(root.querySelector('th')!).backgroundColor,
    }),
    ({ text, line, header }) => {
      const paper = background.match(/\w\w/g)!.map((hex) => parseInt(hex, 16)) as Rgb;
      assert.ok(contrast(over(text, paper), paper) > 7, `text ${text}`);
      assert.ok(contrast(over(line, paper), paper) > 1.35, `line ${line}`);
      assert.ok(contrast(over(header, paper), paper) > 1.1, `header ${header}`);
    }
  );
}

cell(
  'high contrast light keeps dark text',
  '<p>글자</p>',
  { bodyClass: 'vscode-high-contrast vscode-high-contrast-light' },
  (root) => getComputedStyle(root.querySelector('p')!).color,
  (color) => assert.equal(color, 'rgb(28, 35, 51)')
);

cell(
  'words in a narrow table stay whole and a wide table scrolls',
  `<table><tbody><tr><td>번호</td><td>DataFrame</td><td>value_counts_normalize</td><td>sort_values_ascending</td><td>${'긴 설명 '.repeat(40)}</td></tr></tbody></table>`,
  { width: 400 },
  (root) => {
    const lines = [...root.querySelectorAll('td')].slice(0, 4).map((td) => {
      const range = document.createRange();
      range.selectNodeContents(td);
      return new Set([...range.getClientRects()].map((box) => Math.round(box.top))).size;
    });
    const preview = root.getElementById('preview')!;
    preview.scrollLeft = 10_000;
    const end = root.querySelector('td:last-child')!.getBoundingClientRect().right;
    return { lines, end, height: preview.scrollHeight - preview.clientHeight };
  },
  ({ lines, end, height }) => {
    assert.deepEqual(lines, [1, 1, 1, 1]);
    assert.ok(end <= 401, `the last column ends at ${end}`);
    assert.equal(height, 0);
  }
);

cell(
  'long words outside tables still wrap',
  `<p>${'a'.repeat(300)}</p>`,
  { width: 400 },
  (root) => root.querySelector('p')!.scrollWidth,
  (width) => assert.ok(width <= 400)
);

cell(
  'Mermaid labels do not take the word breaking of the cell',
  '<pre style="all: unset;"><div class="mermaid"><span>long_identifier_name</span></div></pre>',
  {},
  (root) => {
    const style = getComputedStyle(root.querySelector('span')!);
    return [style.wordBreak, style.overflowWrap];
  },
  (value) => assert.deepEqual(value, ['normal', 'normal'])
);

cell(
  'align, valign and width of an HTML table are kept',
  `<table width="50%"><thead><tr><th>머리</th></tr></thead><tbody><tr><td align="center">a</td><td align="right" valign="bottom">b</td><td>c</td></tr><tr align="center" valign="middle"><td>d</td></tr></tbody></table>
   <table><tbody><tr><td style="text-align:right">e</td></tr></tbody></table>`,
  {},
  (root) => ({
    cells: [...root.querySelectorAll('th, td')].map((td) => [getComputedStyle(td).textAlign.replace(/^-\w+-/, ''), getComputedStyle(td).verticalAlign]),
    widths: [...root.querySelectorAll('table')].map((table) => Math.round(table.getBoundingClientRect().width)),
  }),
  ({ cells, widths }) => {
    assert.deepEqual(cells, [
      ['left', 'top'],
      ['center', 'top'],
      ['right', 'bottom'],
      ['left', 'top'],
      ['center', 'middle'],
      ['right', 'top'],
    ]);
    assert.deepEqual(widths, [380, 760]);
  }
);

cell(
  'a heading that opens a box, a list item or a centred block adds no gap',
  '<div align="center"><h1>a</h1></div><blockquote><h3>b</h3></blockquote><ul><li><h3>c</h3></li></ul><p>본문</p><h2>d</h2>',
  {},
  (root) => [...root.querySelectorAll('h1, h2, h3')].map((heading) => getComputedStyle(heading).marginTop),
  (margins) => assert.deepEqual(margins, ['0px', '0px', '0px', '30px'])
);

cell(
  'every heading level is smaller than the one above',
  [1, 2, 3, 4, 5, 6].map((level) => `<h${level}>제목</h${level}>`).join(''),
  {},
  (root) => [...root.querySelectorAll('h1, h2, h3, h4, h5, h6')].map((heading) => parseFloat(getComputedStyle(heading).fontSize)),
  (sizes) => assert.deepEqual(sizes, [...new Set(sizes)].sort((a, b) => b - a))
);

cell(
  'code blocks use the same font as inline code',
  '<p><code>a</code></p><pre><code>b</code></pre>',
  {},
  (root) => [...root.querySelectorAll('code')].map((code) => getComputedStyle(code).fontFamily),
  ([inline, block]) => {
    assert.match(inline, /D2Coding/);
    assert.equal(block, inline);
  }
);
