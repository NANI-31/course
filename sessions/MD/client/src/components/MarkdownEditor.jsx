import React, { useState, useMemo } from 'react';
import { marked } from 'marked';
import { 
  Bold, 
  Italic, 
  Heading1, 
  Heading2, 
  Table as TableIcon, 
  Code, 
  Quote, 
  List, 
  Download, 
  FileUp, 
  Sparkles, 
  Copy, 
  Check, 
  Trash2, 
  FileText,
  ArrowRight
} from 'lucide-react';
import { TABLE_STYLES, CODE_THEMES, ACCENT_COLORS } from '../presets/stylePresets';

const DEFAULT_SAMPLE_MD = `# Machine Learning Data Preparation

In modern predictive modeling pipelines, data preparation addresses missing values, categorical encoding, and feature scaling before model training.

## 1. Missing Value Imputation Strategies

When handling incomplete data, choosing the right imputation method depends on the distribution and variance of the features:

| Preprocessing Technique | Best Use Case | Scikit-Learn Estimator |
| :--- | :--- | :--- |
| **Mean Imputation** | Continuous symmetric data without outliers | \`SimpleImputer(strategy="mean")\` |
| **Median Imputation** | Skewed numerical data with extreme outliers | \`SimpleImputer(strategy="median")\` |
| **Mode Imputation** | High-cardinality categorical features | \`SimpleImputer(strategy="most_frequent")\` |
| **KNN Imputation** | Multivariate correlation patterns | \`KNNImputer(n_neighbors=5)\` |

---

## 2. Python Implementation

Here is an end-to-end Python script using a \`Pipeline\` to avoid data leakage:

\`\`\`python
import numpy as np
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

# Construct modular pipeline
num_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Sample dataset
df = pd.DataFrame({"Age": [22, 28, np.nan, 35, 42]})
transformed_data = num_pipeline.fit_transform(df)
print("Pipeline Output:\\n", transformed_data)
\`\`\`

> **Best Practice Tip**: Always fit your imputers and scalers strictly on the training partition to prevent cross-validation data leakage.
`;

export default function MarkdownEditor({ 
  tableStyle, 
  codeTheme, 
  accentColor, 
  format,
  onDirectConvert, 
  onAddToQueue, 
  converting 
}) {
  const [content, setContent] = useState(DEFAULT_SAMPLE_MD);
  const [filename, setFilename] = useState('notes.md');
  const [copied, setCopied] = useState(false);

  const activeAccent = ACCENT_COLORS.find(a => a.id === accentColor) || ACCENT_COLORS[0];
  const activeTable = TABLE_STYLES.find(t => t.id === tableStyle) || TABLE_STYLES[0];
  const activeCode = CODE_THEMES.find(c => c.id === codeTheme) || CODE_THEMES[0];

  // Configure marked parser
  marked.setOptions({
    gfm: true,
    breaks: true
  });

  const parsedHtml = useMemo(() => {
    try {
      return marked.parse(content || '');
    } catch {
      return '<p class="text-rose-500">Error rendering Markdown</p>';
    }
  }, [content]);

  // Statistics
  const stats = useMemo(() => {
    const text = content.trim();
    const words = text ? text.split(/\s+/).length : 0;
    const lines = content ? content.split('\n').length : 0;
    const chars = content.length;
    return { words, lines, chars };
  }, [content]);

  // Text insertion helper
  const insertText = (prefix, suffix = '', defaultText = '') => {
    const textarea = document.getElementById('markdownTextarea');
    if (!textarea) return;

    const start = textarea.selectionStart;
    const end = textarea.selectionEnd;
    const selected = content.substring(start, end) || defaultText;
    const replacement = `${prefix}${selected}${suffix}`;

    const newContent = content.substring(0, start) + replacement + content.substring(end);
    setContent(newContent);

    setTimeout(() => {
      textarea.focus();
      textarea.setSelectionRange(start + prefix.length, start + prefix.length + selected.length);
    }, 50);
  };

  const handleCopy = () => {
    navigator.clipboard.writeText(content);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const handleDownloadMd = () => {
    const blob = new Blob([content], { type: 'text/markdown;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = filename.endsWith('.md') ? filename : `${filename}.md`;
    document.body.appendChild(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  };

  const handleQueueThis = () => {
    const safeName = filename.endsWith('.md') ? filename : `${filename}.md`;
    const file = new File([content], safeName, { type: 'text/markdown' });
    onAddToQueue(file);
  };

  const handleConvertNow = () => {
    const safeName = filename.endsWith('.md') ? filename : `${filename}.md`;
    onDirectConvert(content, safeName);
  };

  // Dynamic CSS classes for preview matching active styles
  const tablePreviewClasses = activeTable.preview;

  return (
    <div className="flex flex-col h-[calc(100vh-140px)] min-h-[600px] space-y-3">
      
      {/* Top Action Bar */}
      <div className="bg-white border border-slate-200/90 rounded-2xl p-3 sm:px-5 flex flex-wrap items-center justify-between gap-3 shadow-xs">
        
        {/* Document Name input */}
        <div className="flex items-center gap-2">
          <FileText className="w-4 h-4 text-blue-600 flex-shrink-0" />
          <input
            type="text"
            value={filename}
            onChange={(e) => setFilename(e.target.value)}
            className="font-bold text-sm text-slate-800 bg-slate-50 border border-slate-200 rounded-lg px-2.5 py-1 focus:bg-white focus:outline-none focus:ring-2 focus:ring-blue-500 w-44 sm:w-56 font-mono"
            placeholder="document.md"
          />
        </div>

        {/* Action Buttons */}
        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={handleCopy}
            className="px-3 py-1.5 rounded-lg border border-slate-200 hover:bg-slate-50 text-slate-700 text-xs font-semibold flex items-center gap-1.5 transition-colors"
            title="Copy Markdown content"
          >
            {copied ? <Check className="w-3.5 h-3.5 text-emerald-600" /> : <Copy className="w-3.5 h-3.5" />}
            <span>{copied ? 'Copied!' : 'Copy'}</span>
          </button>

          <button
            type="button"
            onClick={handleDownloadMd}
            className="px-3 py-1.5 rounded-lg border border-slate-200 hover:bg-slate-50 text-slate-700 text-xs font-semibold flex items-center gap-1.5 transition-colors"
            title="Download as .md file"
          >
            <Download className="w-3.5 h-3.5" />
            <span>Save .md</span>
          </button>

          <button
            type="button"
            onClick={handleQueueThis}
            className="px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-800 text-xs font-semibold flex items-center gap-1.5 transition-colors"
            title="Add to Convert queue"
          >
            <FileUp className="w-3.5 h-3.5 text-blue-600" />
            <span>Add to Queue</span>
          </button>

          <button
            type="button"
            onClick={handleConvertNow}
            disabled={converting || !content.trim()}
            className="px-4 py-1.5 rounded-lg bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 text-white text-xs font-bold shadow-sm flex items-center gap-1.5 transition-all disabled:opacity-50"
          >
            <span>{converting ? 'Converting...' : `Convert to ${format.toUpperCase()}`}</span>
            <ArrowRight className="w-3.5 h-3.5" />
          </button>
        </div>

      </div>

      {/* Editor Main Split Workspace */}
      <div className="flex-1 grid grid-cols-1 lg:grid-cols-2 gap-4 min-h-0">
        
        {/* Left Pane: Editor */}
        <div className="flex flex-col bg-white border border-slate-200/90 rounded-2xl overflow-hidden shadow-xs">
          
          {/* Formatting Toolbar */}
          <div className="bg-slate-50/90 border-b border-slate-200 p-2 flex flex-wrap items-center gap-1">
            <button
              type="button"
              onClick={() => insertText('**', '**', 'bold text')}
              className="p-1.5 hover:bg-slate-200/80 rounded text-slate-600 transition-colors"
              title="Bold"
            >
              <Bold className="w-3.5 h-3.5" />
            </button>
            <button
              type="button"
              onClick={() => insertText('*', '*', 'italic text')}
              className="p-1.5 hover:bg-slate-200/80 rounded text-slate-600 transition-colors"
              title="Italic"
            >
              <Italic className="w-3.5 h-3.5" />
            </button>
            <div className="w-[1px] h-4 bg-slate-300 mx-1" />
            <button
              type="button"
              onClick={() => insertText('# ', '\n', 'Heading 1')}
              className="p-1.5 hover:bg-slate-200/80 rounded text-slate-600 transition-colors"
              title="Heading 1"
            >
              <Heading1 className="w-3.5 h-3.5" />
            </button>
            <button
              type="button"
              onClick={() => insertText('## ', '\n', 'Heading 2')}
              className="p-1.5 hover:bg-slate-200/80 rounded text-slate-600 transition-colors"
              title="Heading 2"
            >
              <Heading2 className="w-3.5 h-3.5" />
            </button>
            <div className="w-[1px] h-4 bg-slate-300 mx-1" />
            <button
              type="button"
              onClick={() => insertText('\n| Column 1 | Column 2 |\n| :--- | :--- |\n| Value 1 | Value 2 |\n\n')}
              className="p-1.5 hover:bg-slate-200/80 rounded text-slate-600 transition-colors flex items-center gap-1 text-xs font-semibold"
              title="Insert Table"
            >
              <TableIcon className="w-3.5 h-3.5" />
              <span>Table</span>
            </button>
            <button
              type="button"
              onClick={() => insertText('\n```python\n# code here\n```\n')}
              className="p-1.5 hover:bg-slate-200/80 rounded text-slate-600 transition-colors flex items-center gap-1 text-xs font-semibold"
              title="Insert Code Block"
            >
              <Code className="w-3.5 h-3.5" />
              <span>Code</span>
            </button>
            <button
              type="button"
              onClick={() => insertText('> ', '\n', 'Important note')}
              className="p-1.5 hover:bg-slate-200/80 rounded text-slate-600 transition-colors"
              title="Quote"
            >
              <Quote className="w-3.5 h-3.5" />
            </button>
            <button
              type="button"
              onClick={() => insertText('- ', '\n', 'List item')}
              className="p-1.5 hover:bg-slate-200/80 rounded text-slate-600 transition-colors"
              title="Bullet list"
            >
              <List className="w-3.5 h-3.5" />
            </button>

            <div className="ml-auto flex items-center gap-2">
              <button
                type="button"
                onClick={() => setContent('')}
                className="p-1.5 text-slate-400 hover:text-rose-600 hover:bg-rose-50 rounded transition-colors"
                title="Clear content"
              >
                <Trash2 className="w-3.5 h-3.5" />
              </button>
              <button
                type="button"
                onClick={() => setContent(DEFAULT_SAMPLE_MD)}
                className="text-[11px] font-semibold text-blue-600 hover:underline px-1"
                title="Reset to sample"
              >
                Reset Demo
              </button>
            </div>
          </div>

          {/* Code Textarea */}
          <textarea
            id="markdownTextarea"
            value={content}
            onChange={(e) => setContent(e.target.value)}
            placeholder="Type or paste your Markdown content here..."
            className="flex-1 w-full p-4 font-mono text-xs leading-relaxed text-slate-800 bg-white focus:outline-none resize-none custom-scrollbar"
            spellCheck="false"
          />

          {/* Stats Bar */}
          <div className="bg-slate-50 border-t border-slate-200/80 px-4 py-1.5 flex items-center justify-between text-[11px] text-slate-400 font-mono">
            <span>Lines: {stats.lines}</span>
            <span>Words: {stats.words}</span>
            <span>Characters: {stats.chars}</span>
          </div>

        </div>

        {/* Right Pane: Live Rendered Preview */}
        <div className="flex flex-col bg-white border border-slate-200/90 rounded-2xl overflow-hidden shadow-xs text-left">
          
          {/* Preview Header */}
          <div className="bg-slate-50/90 border-b border-slate-200 px-4 py-2.5 flex items-center justify-between">
            <span className="text-xs font-bold uppercase tracking-wider text-slate-700 flex items-center gap-1.5">
              <Sparkles className="w-3.5 h-3.5 text-blue-600" />
              <span>Live Rendered Preview</span>
            </span>
            <span className="text-[11px] font-medium text-slate-500 bg-white px-2 py-0.5 rounded border border-slate-200">
              Style: {activeTable.name}
            </span>
          </div>

          {/* Rendered HTML Container */}
          <div className="flex-1 p-6 sm:p-8 overflow-y-auto custom-scrollbar prose max-w-none">
            <div 
              className="markdown-preview-output space-y-4 text-xs leading-relaxed text-slate-700"
              style={{
                '--accent-color': activeAccent.hex
              }}
              dangerouslySetInnerHTML={{ __html: parsedHtml }}
            />
          </div>

          <div className="bg-slate-50 border-t border-slate-200/80 px-4 py-1.5 text-right text-[11px] text-slate-400 italic">
            * Markdown tables, code blocks, and headers render with your chosen custom styles.
          </div>

        </div>

      </div>

    </div>
  );
}
