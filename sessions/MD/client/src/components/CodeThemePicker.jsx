import React from 'react';
import { CheckCircle2, Code2 } from 'lucide-react';
import { CODE_THEMES } from '../presets/stylePresets';

export default function CodeThemePicker({ selectedId, onSelect }) {
  return (
    <div className="space-y-3">
      <div className="flex items-center justify-between">
        <label className="text-xs font-bold text-slate-700 uppercase tracking-wider flex items-center gap-1.5">
          <Code2 className="w-3.5 h-3.5 text-blue-600" /> Predefined Code Theme:
        </label>
        <span className="text-[11px] text-slate-500 font-medium">Syntax styling in PDF</span>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-2.5">
        {CODE_THEMES.map((theme) => {
          const isSelected = selectedId === theme.id;

          return (
            <div
              key={theme.id}
              onClick={() => onSelect(theme.id)}
              className={`p-2.5 rounded-xl border-2 transition-all cursor-pointer text-left ${
                isSelected
                  ? 'border-blue-600 bg-blue-50/20 shadow-sm ring-1 ring-blue-600'
                  : 'border-slate-200 bg-white hover:border-blue-300 hover:bg-slate-50/60'
              }`}
            >
              <div className="flex items-center justify-between mb-1.5">
                <span className="font-semibold text-xs text-slate-800 truncate">{theme.name}</span>
                {isSelected ? (
                  <CheckCircle2 className="w-3.5 h-3.5 text-blue-600 flex-shrink-0" />
                ) : (
                  <div className="w-3.5 h-3.5 rounded-full border border-slate-300" />
                )}
              </div>

              {/* Mini Code Snippet Preview */}
              <div className={`p-2 rounded border font-mono text-[10px] leading-relaxed overflow-hidden ${theme.bg}`}>
                <div>
                  <span className={theme.keywordColor}>import</span> pandas <span className={theme.keywordColor}>as</span> pd
                </div>
                <div>
                  df.<span className={theme.funcColor}>fillna</span>(val)
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
