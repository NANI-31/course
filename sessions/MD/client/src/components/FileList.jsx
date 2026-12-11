import React from 'react';
import { FileText, X, Plus } from 'lucide-react';

export default function FileList({ files, onRemove, onClear, onAddMoreTrigger }) {
  if (files.length === 0) return null;

  const formatBytes = (bytes) => {
    if (bytes === 0) return '0 B';
    const k = 1024;
    const sizes = ['B', 'KB', 'MB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return (bytes / Math.pow(k, i)).toFixed(1) + ' ' + sizes[i];
  };

  return (
    <div className="bg-slate-50/90 border border-slate-200 rounded-xl p-3.5 my-4 text-left">
      <div className="flex justify-between items-center pb-2 mb-2 border-b border-slate-200">
        <div className="flex items-center gap-1.5 text-xs font-bold text-slate-700 uppercase tracking-wider">
          <span>Selected Files</span>
          <span className="bg-blue-600 text-white px-2 py-0.5 rounded-full text-[11px] font-semibold">
            {files.length}
          </span>
        </div>
        <button
          type="button"
          onClick={onClear}
          className="text-xs font-semibold text-rose-500 hover:text-rose-700 hover:bg-rose-50 px-2 py-1 rounded transition-colors"
        >
          Clear All
        </button>
      </div>

      <div className="max-h-44 overflow-y-auto space-y-1.5 pr-1 custom-scrollbar">
        {files.map((file, idx) => (
          <div
            key={`${file.name}-${idx}`}
            className="flex items-center justify-between bg-white px-3 py-2 rounded-lg border border-slate-200/90 text-sm shadow-sm hover:border-slate-300 transition-colors"
          >
            <div className="flex items-center gap-2 overflow-hidden min-w-0 pr-2">
              <FileText className="w-4 h-4 text-blue-500 flex-shrink-0" />
              <span className="font-medium text-slate-800 truncate" title={file.name}>
                {file.name}
              </span>
              <span className="text-xs text-slate-400 whitespace-nowrap flex-shrink-0">
                ({formatBytes(file.size)})
              </span>
            </div>
            <button
              type="button"
              onClick={() => onRemove(idx)}
              className="flex-shrink-0 p-1 text-slate-400 hover:text-rose-600 hover:bg-rose-50 rounded transition-colors"
              title="Remove file"
            >
              <X className="w-4 h-4" />
            </button>
          </div>
        ))}
      </div>

      <div className="mt-2.5 pt-2 border-t border-slate-200/80 text-right">
        <button
          type="button"
          onClick={onAddMoreTrigger}
          className="text-xs font-semibold text-blue-600 hover:text-blue-800 hover:underline inline-flex items-center gap-1"
        >
          <Plus className="w-3.5 h-3.5" /> Add more files
        </button>
      </div>
    </div>
  );
}
