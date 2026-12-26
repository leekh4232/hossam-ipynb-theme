import * as vscode from 'vscode';

const COMMAND = 'hossam-notebook-theme.openHelp';
const HELP_PAGE = 'https://hossam.kr/apps/hossam-ipynb-theme/usage.html';

export function registerHelp(context: vscode.ExtensionContext): void {
  context.subscriptions.push(
    vscode.commands.registerCommand(COMMAND, () =>
      vscode.env.openExternal(vscode.Uri.parse(HELP_PAGE))
    )
  );
}
