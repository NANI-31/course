import React, { useRef, useState } from 'react';
import { UploadCloud } from 'lucide-react';

export default function DropZone({ onFilesAdded }) {
  const [isDragOver, setIsDragOver] = useState(false);
  const fileInputRef = useRef(null);

  const handleDragOver = (e) => {
    e.preventDefault();
    setIsDragOver(true);
  };

  const handleDragLeave = () => {
    setIsDragOver(false);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setIsDragOver(false);
    if (e.dataTransfer.files && e.dataTransfer.files.length > 0) {
      onFilesAdded(Array.from(e.dataTransfer.files));
    }
  };

  const handleInputChange = (e) => {
    if (e.target.files && e.target.files.length > 0) {
      onFilesAdded(Array.from(e.target.files));
      e.target.value = '';
    }
  };

  return (
    <div>
      <input
        type="file"
        ref={fileInputRef}
        accept=".md,text/markdown,text/plain"
        multiple
        className="hidden"
        onChange={handleInputChange}
      />
      <div
        onClick={() => fileInputRef.current?.click()}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
        className={`border-2 border-dashed rounded-2xl p-6 sm:p-7 cursor-pointer transition-all text-center group ${
          isDragOver
            ? 'border-blue-500 bg-blue-50/70 scale-[1.01]'
            : 'border-slate-300 bg-slate-50/60 hover:bg-blue-50/40 hover:border-blue-400'
        }`}
      >
        <div className="w-12 h-12 bg-white rounded-2xl border border-slate-200/80 shadow-sm flex items-center justify-center mx-auto mb-2.5 text-blue-600 transition-transform group-hover:scale-110">
          <UploadCloud className="w-6 h-6" />
        </div>
        <div className="text-sm font-semibold text-slate-800 group-hover:text-blue-600 transition-colors">
          Click to choose or drop Markdown files here
        </div>
        <div className="text-xs text-slate-400 mt-1">
          Multi-select supported — select multiple files using{' '}
          <kbd className="px-1.5 py-0.5 text-[10px] bg-slate-200/80 rounded border border-slate-300 font-mono text-slate-600">
            Ctrl
          </kbd>{' '}
          or{' '}
          <kbd className="px-1.5 py-0.5 text-[10px] bg-slate-200/80 rounded border border-slate-300 font-mono text-slate-600">
            Shift
          </kbd>
        </div>
      </div>
    </div>
  );
}
