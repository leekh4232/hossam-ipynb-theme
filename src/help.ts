import * as vscode from 'vscode';

const COMMAND = 'hossam-notebook-theme.openHelp';
const HELP_PAGE = 'https://leekh4232.github.io/hossam-ipynb-theme/usage.html';

export function registerHelp(context: vscode.ExtensionContext): void {
  context.subscriptions.push(
    vscode.commands.registerCommand(COMMAND, () =>
      vscode.env.openExternal(vscode.Uri.parse(HELP_PAGE))
    )
  );
}
