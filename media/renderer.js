// Notebook renderer that extends VS Code's built-in markdown cell renderer
// (vscode.markdown-it-renderer) only to add the Hossam stylesheet.
//
// Each rendered markdown cell lives in its own shadow root. The built-in
// renderer copies every element in document.head with the class
// "markdown-style" into each new shadow root, after its own default styles,
// so a <link class="markdown-style"> placed here reaches every cell and wins
// over the defaults at equal specificity. The markdown-math (KaTeX) extension
// adds its stylesheet the same way.
export async function activate(ctx) {
  const markdownItRenderer = await ctx.getRenderer('vscode.markdown-it-renderer');
  if (!markdownItRenderer) {
    throw new Error("Could not load 'vscode.markdown-it-renderer'");
  }

  const link = document.createElement('link');
  link.rel = 'stylesheet';
  link.classList.add('markdown-style');
  link.href = new URL('./hossam-notebook.css', import.meta.url).href;
  document.head.appendChild(link);
}
