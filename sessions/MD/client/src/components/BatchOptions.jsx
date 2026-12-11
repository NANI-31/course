import React from 'react';
import { Archive, Layers, FileOutput } from 'lucide-react';

export default function BatchOptions({ mode, onChange, count }) {
  if (count <= 1) return null;

  return (
    <div className="bg-blue-50/70 border border-blue-200/90 rounded-xl p-3.5 my-4 text-left">
      <span className="block text-xs font-bold text-blue-900 uppercase tracking-wider mb-2">
        Batch Output Mode ({count} Files):
      </span>
      <div className="space-y-2">
        <label className="flex items-start gap-2.5 text-xs sm:text-sm text-slate-700 cursor-pointer">
          <input
            type="radio"
            name="batchMode"
            value="zip"
            checked={mode === 'zip'}
            onChange={() => onChange('zip')}
            className="mt-0.5 accent-blue-600 cursor-pointer"
          />
          <div>
            <strong className="text-slate-800 flex items-center gap-1.5">
              <Archive className="w-3.5 h-3.5 text-blue-600" /> ZIP Archive
            </strong>
            <span className="text-slate-500 text-xs">Download all converted files in one compressed .zip</span>
          </div>
        </label>

        <label className="flex items-start gap-2.5 text-xs sm:text-sm text-slate-700 cursor-pointer">
          <input
            type="radio"
            name="batchMode"
            value="individual"
            checked={mode === 'individual'}
            onChange={() => onChange('individual')}
            className="mt-0.5 accent-blue-600 cursor-pointer"
          />
          <div>
            <strong className="text-slate-800 flex items-center gap-1.5">
              <FileOutput className="w-3.5 h-3.5 text-blue-600" /> Individual Downloads
            </strong>
            <span className="text-slate-500 text-xs">Download each file sequentially</span>
          </div>
        </label>

        <label className="flex items-start gap-2.5 text-xs sm:text-sm text-slate-700 cursor-pointer">
          <input
            type="radio"
            name="batchMode"
            value="merge"
            checked={mode === 'merge'}
            onChange={() => onChange('merge')}
            className="mt-0.5 accent-blue-600 cursor-pointer"
          />
          <div>
            <strong className="text-slate-800 flex items-center gap-1.5">
              <Layers className="w-3.5 h-3.5 text-blue-600" /> Merge into Single Document
            </strong>
            <span className="text-slate-500 text-xs">Combine all selected files into one single PDF or Word document</span>
          </div>
        </label>
      </div>
    </div>
  );
}
