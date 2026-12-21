"""소개 사이트(docs/) 단계 그림 SVG 생성기. 설치 · 사용 방법 페이지의 화면을 단순화해 그린다.

실행: python3 scripts/site_figures.py  (docs/assets/img/*.svg를 다시 씀. 다른 폴더에 쓰려면 경로를 인자로 줌)
공통 규칙: 강조색 #E53935, 번호 원 흰 글자, 창 모서리 6px, 폭 720px, 시스템 글꼴, 외부 자원 없음.
틀과 조각은 leekh4232/notepdf의 scripts/site_figures.py와 같은 모양이다.
"""
import os
import sys
from xml.sax.saxutils import escape

W = 720
RED = '#E53935'
FONT = "system-ui,-apple-system,'Segoe UI','Apple SD Gothic Neo','Malgun Gothic',sans-serif"
MONO = "ui-monospace,'SF Mono',Menlo,Consolas,monospace"
INK, INK2 = '#1f2430', '#5c637d'
BLUE = '#0b62c4'
VS_BLUE = '#0078d4'


def tw(s, size=14):
    return sum(size * (0.98 if ord(c) > 0x1100 else 0.56) for c in s)


def t(x, y, s, size=14, fill=INK, weight=400, anchor='start', mono=False):
    fam = MONO if mono else FONT
    sp = ' xml:space="preserve"' if mono else ''
    return (f'<text{sp} x="{x:.0f}" y="{y:.0f}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}" font-family="{fam}">{escape(s)}</text>')


def rect(x, y, w, h, fill='#fff', stroke=None, rx=0, sw=1):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{st}/>'


# 강조 표시 --------------------------------------------------------------
def hl(x, y, w, h):
    return rect(x - 4, y - 4, w + 8, h + 8, 'none', RED, 4, 3)


def badge(x, y, n):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{RED}"/>'
            + t(x, y + 5, str(n), 14, '#fff', 700, 'middle'))


def mark(n, x, y, w, h, side='left'):
    """누를 곳: 빨간 테두리와 번호 원."""
    bx = x - 20 if side == 'left' else x + w + 20
    return hl(x, y, w, h) + badge(bx, y + h / 2, n)


def note(x, y, s, dark=True):
    """그림 안의 짧은 설명 글."""
    return t(x, y, s, 13, '#cfd3dc' if dark else INK2)


# 창 틀 ------------------------------------------------------------------
def chrome(x, y, w, h, tab, url):
    s = rect(x, y, w, h, '#fff', '#9aa1b1', 6)
    s += f'<path d="M{x+1} {y+36}V{y+7}a6 6 0 0 1 6-6h{w-14}a6 6 0 0 1 6 6V{y+36}z" fill="#dfe3ea"/>'
    s += rect(x + 10, y + 6, 260, 30, '#fff', None, 6)
    s += t(x + 24, y + 26, tab, 12, INK)
    s += rect(x + 10, y + 42, w - 20, 28, '#eef0f4', None, 14)
    s += t(x + 30, y + 61, url, 13, INK2)
    s += f'<path d="M{x} {y+76}h{w}" stroke="#d5d8df"/>'
    return s


DARK = dict(bg='#1f1f1f', side='#181818', bar='#2b2b2b', txt='#cccccc', dim='#8b8b8b', sel='#37373d',
            act='#ffffff', idle='#7a7a7a')
LIGHT = dict(bg='#ffffff', side='#f8f8f8', bar='#dddddd', txt='#3b3b3b', dim='#767676', sel='#e4e6f1',
             act='#1f1f1f', idle='#8a8a8a')


def vscode(x, y, w, h, files=(), sel=None, act=0, side_title='탐색기', c=DARK):
    s = rect(x, y, w, h, c['bg'], '#9aa1b1', 6)
    s += f'<path d="M{x+1} {y+30}V{y+7}a6 6 0 0 1 6-6h{w-14}a6 6 0 0 1 6 6V{y+30}z" fill="{c["bar"]}"/>'
    mx = x + 14
    for m in ('파일', '편집', '선택', '보기', '이동'):
        s += t(mx, y + 20, m, 12, c['txt'])
        mx += tw(m, 12) + 16
    s += t(x + w - 16, y + 20, 'Visual Studio Code', 12, c['dim'], 400, 'end')
    s += rect(x + 1, y + 30, 44, h - 31, c['side'])
    for i in range(4):
        iy = y + 46 + i * 44
        col = c['act'] if i == act else c['idle']
        if i == act:
            s += f'<path d="M{x+2} {iy-12}v28" stroke="{col}" stroke-width="2"/>'
        if i == 3:  # 확장: 네모 네 개
            s += (rect(x + 14, iy - 6, 7, 7, 'none', col) + rect(x + 23, iy - 6, 7, 7, 'none', col)
                  + rect(x + 14, iy + 3, 7, 7, 'none', col) + rect(x + 25, iy - 9, 7, 7, 'none', col))
        else:
            s += rect(x + 14, iy - 7, 16, 18, 'none', col, 2)
    if side_title is not None:
        s += rect(x + 45, y + 30, 210, h - 31, c['side'])
        s += f'<path d="M{x+255} {y+30}v{h-31}" stroke="{c["bar"]}"/>'
        s += t(x + 60, y + 52, side_title, 11, c['dim'], 600)
        for i, f in enumerate(files):
            fy = y + 70 + i * 24
            if f == sel:
                s += rect(x + 46, fy, 208, 22, c['sel'])
            s += t(x + 66, fy + 16, f, 13, c['txt'])
    return s


# 조각 -------------------------------------------------------------------
def button(x, y, label, primary=True, w=None, h=30, fill=None):
    w = w or max(84, tw(label, 13) + 32)
    if primary:
        s = rect(x, y, w, h, fill or VS_BLUE, None, 4) + t(x + w / 2, y + h / 2 + 5, label, 13, '#fff', 600, 'middle')
    else:
        s = rect(x, y, w, h, '#3a3d41', '#5a5d61', 4) + t(x + w / 2, y + h / 2 + 5, label, 13, '#eee', 500, 'middle')
    return s


def field(x, y, w, text, h=30):
    return rect(x, y, w, h, '#3c3c3c', VS_BLUE, 4) + t(x + 10, y + h / 2 + 5, text, 13, '#e6e6e6')


def menu(x, y, w, items, row=30):
    """어두운 메뉴. items: 문자열(구분선은 '-'). 각 항목의 y를 돌려준다."""
    hgt = sum(9 if i == '-' else row for i in items) + 8
    s = rect(x, y, w, hgt, '#252526', '#454545', 6)
    pos, cy = [], y + 4
    for it in items:
        if it == '-':
            s += f'<path d="M{x+8} {cy+4.5}h{w-16}" stroke="#454545"/>'
            pos.append(cy)
            cy += 9
            continue
        s += t(x + 14, cy + row / 2 + 5, it, 13, '#e6e6e6')
        pos.append(cy)
        cy += row
    return s, pos


def palette(x, y, w, query, items, sel=0):
    """VS Code 명령 팔레트. items: (왼쪽 글, 오른쪽 글) 또는 글."""
    rowh = 26
    s = rect(x, y, w, 46 + rowh * len(items), '#252526', '#454545', 6)
    s += field(x + 8, y + 8, w - 16, query, 28)
    for i, it in enumerate(items):
        left, right = it if isinstance(it, tuple) else (it, '')
        iy = y + 42 + i * rowh
        if i == sel:
            s += rect(x + 4, iy, w - 8, rowh - 2, '#04395e', None, 3)
        s += t(x + 16, iy + 17, left, 13, '#e6e6e6')
        if right:
            s += t(x + w - 16, iy + 17, right, 12, '#9da1a6', 400, 'end')
    return s


def ext_icon(x, y, size=36):
    return (rect(x, y, size, size, '#3b4cca', None, 6)
            + t(x + size / 2, y + size * 0.66, 'H', size * 0.45, '#fff', 700, 'middle'))


EXT = 'Hossam Notebook Theme'


def ext_result(y, installed=False):
    """확장 보기의 검색 결과 한 줄. 설치 단추 위치를 돌려준다."""
    s = rect(86, y, 208, 64, '#37373d', None, 2) + ext_icon(96, y + 10)
    s += t(140, y + 24, EXT, 11, '#fff', 700) + t(140, y + 44, 'leekh', 12, DARK['dim'])
    if installed:
        return s + t(274, y + 48, '⚙', 15, DARK['txt'], 400, 'middle'), None
    return s + button(244, y + 32, '설치', w=42, h=24), (244, y + 32, 42, 24)


def ext_detail(disable_mark=False):
    s = vscode(40, 20, 640, 300, act=3, side_title='확장')
    s += field(96, 82, 196, 'Hossam Notebook')
    s += ext_result(122, installed=True)[0]
    s += rect(296, 51, 230, 24, DARK['bg']) + t(310, 68, f'확장: {EXT}', 12, '#fff')
    s += ext_icon(318, 80, 64)
    s += t(400, 102, EXT, 18, '#fff', 700) + t(400, 124, 'leekh  ·  VS Code 노트북 마크다운 셀 테마', 12, DARK['dim'])
    s += button(400, 140, '사용 안 함', False, 96) + button(504, 140, '제거', False, 64)
    s += t(318, 226, '이 확장은 전역적으로 사용하도록 설정되었습니다.', 12, DARK['dim'])
    return s, (hl(400, 140, 96, 30) + badge(448, 194, 1) if disable_mark else '')


# 노트북 -----------------------------------------------------------------
# 마크다운 셀 테마 색(media/hossam-notebook.css와 같은 값)
NB_DARK = dict(ink='#f0f0f0', sub='#acacac', line='#2a2a2a', soft='#1c1c1c', chip='#2e2e2e', accent='#8c9cff',
               note_bg='#29230f', note_bar='#d9a514')
NB_LIGHT = dict(ink='#1c2333', sub='#5a6478', line='#d5dae4', soft='#f1f3f8', chip='#dfe3ec', accent='#3b4cca',
                note_bg='#fff8e1', note_bar='#e0a800')


def nb_top(c, name='lesson01.ipynb'):
    """노트북 탭과 위쪽 도구 줄 (편집기 영역 86~680)."""
    s = rect(86, 51, 150, 24, c['bg']) + t(100, 68, name, 12, c['act'])
    s += f'<path d="M86 75h594" stroke="{c["bar"]}"/>'
    s += t(104, 96, '+ 코드', 12, c['txt']) + t(160, 96, '+ Markdown', 12, c['txt']) + t(254, 96, '▷ 모두 실행', 12, c['txt'])
    return s


def nb_cell(y, c, nb, marks=False):
    """렌더된 마크다운 셀 하나. 각 요소의 자리에 번호를 붙일 수 있다."""
    x, right = 116, 560
    s = t(x, y + 22, '1. 데이터 불러오기', 22, nb['ink'], 700)
    s += rect(x, y + 34, right - x, 2, nb['ink'])
    y2 = y + 70
    s += rect(x, y2 - 15, 4, 22, nb['accent']) + t(x + 12, y2 + 2, '데이터 살펴보기', 16, nb['ink'], 700)
    y3 = y2 + 34
    pre = 'pandas의 '
    cx = x + tw(pre, 13) + 4
    code = 'read_csv()'
    cw = len(code) * 12 * 0.62 + 10  # 고정폭 글꼴은 tw()보다 넓다
    s += t(x, y3, pre, 13, nb['ink']) + rect(cx, y3 - 14, cw, 19, nb['soft'], nb['chip'], 3)
    s += t(cx + 5, y3, code, 12, nb['ink'], 400, 'start', True) + t(cx + cw + 4, y3, '로 파일을 읽습니다.', 13, nb['ink'])
    y4 = y3 + 18
    s += rect(x, y4, right - x, 38, nb['note_bg'], None, 6) + rect(x, y4, 5, 38, nb['note_bar'])
    s += t(x + 16, y4 + 24, '실습 파일은 data 폴더에 있습니다.', 13, nb['ink'])
    y5 = y4 + 54
    cols = (x, x + 120, x + 260, right)
    for r in range(3):
        ry = y5 + r * 26
        if r == 0:
            s += rect(x, ry, right - x, 26, nb['soft'])
        for ci, label in enumerate((('이름', '나이', '반'), ('지민', '21', 'A'), ('서준', '23', 'B'))[r]):
            s += t(cols[ci] + 8, ry + 18, label, 12, nb['ink'], 700 if r == 0 else 400)
    for gx in cols:
        s += f'<path d="M{gx} {y5}v78" stroke="{nb["line"]}"/>'
    for r in range(4):
        s += f'<path d="M{x} {y5 + r * 26}h{right - x}" stroke="{nb["line"]}"/>'
    if marks:  # 번호는 모두 오른쪽 한 줄에 둔다
        for n, (bx, by, bw, bh) in enumerate(((x, y + 2, right - x, 36), (x, y2 - 15, 140, 22),
                                               (cx, y3 - 14, cw, 19), (x, y4, right - x, 38),
                                               (x, y5, right - x, 78)), 1):
            s += hl(bx, by, bw, bh) + badge(right + 28, by + bh / 2, n)
    return s


# 그림 정의 --------------------------------------------------------------
FIGS = {}


def fig(name, h):
    def deco(fn):
        FIGS[name] = (h, fn)
        return fn
    return deco


@fig('ext-search', 320)
def _():
    s = vscode(40, 20, 640, 280, act=3, side_title='확장')
    s += field(96, 82, 196, 'Hossam Notebook')
    r, btn = ext_result(122)
    s += r + mark(1, 54, 188, 18, 22) + mark(2, 96, 82, 196, 30, 'right') + mark(3, *btn, 'right')
    return s + note(340, 152, '이름이 Hossam Notebook Theme이고') + note(340, 172, '게시자가 leekh인지 확인합니다.')


@fig('ext-installed', 340)
def _():
    s, _ = ext_detail()
    return s + hl(400, 140, 168, 30) + badge(600, 155, 1) + note(318, 276, '사용 안 함 · 제거 단추가 보이면 설치된 것입니다.')


@fig('web-market', 320)
def _():
    s = chrome(40, 20, 640, 280, 'Hossam Notebook Theme - Visual Studio M…',
               'marketplace.visualstudio.com/items?itemName=leekh.hossam-notebook-theme')
    s += ext_icon(70, 118, 72)
    s += t(162, 140, EXT, 22, INK, 700) + t(162, 166, 'leekh', 14, BLUE)
    s += t(162, 190, 'VS Code 노트북 마크다운 셀을 Hossam MD Viewer 테마로', 13, INK2)
    s += button(162, 214, 'Install', w=96, fill='#107c10')
    return s + mark(1, 162, 214, 96, 30)


@fig('web-open', 300)
def _():
    s = chrome(40, 20, 640, 260, 'Hossam Notebook Theme - Visual Studio M…',
               'marketplace.visualstudio.com/items?itemName=leekh.hossam-notebook-theme')
    s += '<rect x="41" y="97" width="638" height="182" fill="#000" fill-opacity="0.25"/>'
    s += rect(170, 90, 380, 150, '#fff', '#b9bfcc', 8)
    s += t(190, 120, 'Visual Studio Code을(를) 여시겠습니까?', 15, INK, 700)
    s += t(190, 146, 'marketplace.visualstudio.com에서 이 애플리케이션을', 12, INK2)
    s += t(190, 164, '열려고 합니다.', 12, INK2)
    s += button(304, 194, 'Visual Studio Code 열기', w=170, fill='#1a73e8')
    s += rect(482, 194, 56, 30, '#fff', '#b9bfcc', 4) + t(510, 214, '취소', 13, INK, 500, 'middle')
    return s + mark(1, 304, 194, 170, 30, 'left')


@fig('vsix-download', 320)
def _():
    s = chrome(40, 20, 640, 280, 'Hossam Notebook Theme - Visual Studio M…',
               'marketplace.visualstudio.com/items?itemName=leekh.hossam-notebook-theme')
    s += ext_icon(70, 110, 40) + t(124, 137, EXT, 18, INK, 700)
    tabs = (('Overview', 70), ('Version History', 160), ('Q & A', 320), ('Rating & Review', 384))
    for label, tx in tabs:
        s += t(tx, 186, label, 13, BLUE if label == 'Version History' else INK2, 600 if label == 'Version History' else 400)
    s += f'<path d="M70 196h580" stroke="#d5d8df"/>' + rect(160, 194, tw('Version History', 13), 3, BLUE)
    s += t(70, 230, 'Version', 12, INK2, 600) + t(220, 230, 'Last Updated', 12, INK2, 600)
    s += t(70, 258, '0.1.0', 13, INK) + t(220, 258, '2026-12-21', 13, INK) + t(560, 258, 'Download', 13, BLUE, 600)
    return s + mark(1, 160, 172, tw('Version History', 13), 20, 'right') + mark(2, 560, 244, tw('Download', 13), 20, 'right')


@fig('vsix-install', 340)
def _():
    s = vscode(40, 20, 640, 300, act=3, side_title='확장')
    s += t(276, 52, '…', 16, DARK['txt'], 700, 'middle') + mark(1, 266, 38, 20, 20, 'right')
    m, pos = menu(268, 70, 240, ['업데이트 확인', '사용 가능한 업데이트 설치', '-', 'VSIX에서 설치...'])
    s += m + mark(2, 272, pos[3] + 2, 232, 26, 'right')
    return s + note(320, 230, '내려받은 .vsix 파일을 고르면 설치됩니다.')


@fig('use-open', 340)
def _():
    files = ('data', 'lesson01.ipynb', 'README.md')
    s = vscode(40, 20, 640, 300, files, 'lesson01.ipynb')
    s += mark(1, 86, 114, 208, 22, 'right')
    s += rect(296, 51, 150, 24, DARK['bg']) + t(310, 68, 'lesson01.ipynb', 12, '#fff')
    s += f'<path d="M296 75h384" stroke="{DARK["bar"]}"/>'
    s += t(344, 96, '+ 코드', 12, DARK['txt']) + t(400, 96, '+ Markdown', 12, DARK['txt'])
    s += t(344, 126, '1. 데이터 불러오기', 18, NB_DARK['ink'], 700) + rect(344, 136, 310, 2, NB_DARK['ink'])
    s += rect(344, 152, 310, 60, '#181818', '#2b2b2b', 4) + t(356, 176, 'import pandas as pd', 12, '#9cdcfe', 400, 'start', True)
    return s + note(344, 250, '파일을 누르면 노트북 편집기로 열립니다.')


def render_fig(c, nb):
    s = vscode(40, 20, 640, 400, side_title=None, c=c)
    return s + nb_top(c) + nb_cell(106, c, nb, marks=True)


@fig('use-render-dark', 420)
def _():
    return render_fig(DARK, NB_DARK)


@fig('use-render-light', 420)
def _():
    return render_fig(LIGHT, NB_LIGHT)


@fig('use-edit', 340)
def _():
    s = vscode(40, 20, 640, 300, side_title=None) + nb_top(DARK)
    s += rect(108, 112, 560, 120, '#181818', VS_BLUE, 4, 1.5)
    src = ('# 1. 데이터 불러오기', '## 데이터 살펴보기', 'pandas의 `read_csv()`로 파일을 읽습니다.', '> 실습 파일은 data 폴더에 있습니다.')
    for i, ln in enumerate(src):
        s += t(124, 142 + i * 24, ln, 13, '#ce9178' if ln.startswith(('#', '>')) else DARK['txt'], 400, 'start', True)
    s += rect(560, 100, 100, 24, '#252526', '#454545', 4)
    s += f'<path d="M574 112l4 4 8-9" stroke="#e6e6e6" stroke-width="1.6" fill="none"/>'
    s += t(604, 117, '▷', 12, '#e6e6e6') + t(634, 117, '⋯', 13, '#e6e6e6')
    s += mark(1, 568, 102, 24, 20, 'left')
    s += note(124, 266, '✓ 단추 또는 Shift+Enter를 누르면 테마가 적용된 모양으로 바뀝니다.')
    return s + note(124, 290, '다시 고치려면 렌더된 셀을 두 번 누릅니다.')


@fig('use-theme-cmd', 300)
def _():
    s = vscode(40, 20, 640, 260, side_title=None)
    items = [('기본 설정: 색 테마', 'Ctrl+K Ctrl+T'), '기본 설정: 파일 아이콘 테마', '기본 설정: 제품 아이콘 테마']
    s += palette(180, 56, 440, '>색 테마', items)
    return s + mark(1, 188, 64, 424, 28, 'right') + mark(2, 184, 98, 432, 24, 'right')


@fig('use-theme-pick', 300)
def _():
    s = vscode(40, 20, 640, 260, side_title=None)
    items = [('Hossam Notebook Light', '밝은 테마'), ('Hossam Notebook Dark', '어두운 테마')]
    s += palette(180, 56, 440, 'Hossam', items, sel=1)
    s += mark(1, 184, 124, 432, 24, 'right')
    return s + note(196, 196, '위아래 화살표로 옮기면 미리 보이고, Enter로 정합니다.')


@fig('use-disable', 340)
def _():
    s, m = ext_detail(disable_mark=True)
    return s + m + note(318, 276, '노트북 탭을 닫았다가 다시 열면 기본 모양으로 돌아갑니다.')


# 출력 -------------------------------------------------------------------
def render(name):
    h, fn = FIGS[name]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">\n'
            f'<rect width="{W}" height="{h}" rx="6" fill="#e9ecf2"/>\n{fn()}\n</svg>\n')


if __name__ == '__main__':
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, 'docs', 'assets', 'img')
    os.makedirs(out, exist_ok=True)
    for n in FIGS:
        with open(os.path.join(out, n + '.svg'), 'w') as f:
            f.write(render(n))
    print(len(FIGS))
