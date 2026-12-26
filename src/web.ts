import * as vscode from 'vscode';
import { COMMAND, REPO } from './feedback/config';
import { registerHelp } from './help';

// Entry for VS Code in the browser. GitHub's sign-in addresses do not answer
// requests from web pages, so Send Feedback opens the new-issue page instead.
// Without this entry the notebook theme would not install there either.
export function activate(context: vscode.ExtensionContext): void {
  context.subscriptions.push(
    vscode.commands.registerCommand(COMMAND, () =>
      vscode.env.openExternal(vscode.Uri.parse(`https://github.com/${REPO}/issues/new`))
    )
  );
  registerHelp(context);
}
