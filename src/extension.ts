import * as vscode from 'vscode';
import { registerFeedback } from './feedback/form';
import { registerHelp } from './help';

// Runs only when one of its commands is called. The notebook theme itself
// is media/renderer.js, which VS Code loads without activating the extension.
export function activate(context: vscode.ExtensionContext): void {
  registerFeedback(context);
  registerHelp(context);
}
