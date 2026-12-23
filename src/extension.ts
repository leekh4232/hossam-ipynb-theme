import * as vscode from 'vscode';
import { registerFeedback } from './feedback/form';

// Runs only when the Send Feedback command is called. The notebook theme itself
// is media/renderer.js, which VS Code loads without activating the extension.
export function activate(context: vscode.ExtensionContext): void {
  registerFeedback(context);
}
