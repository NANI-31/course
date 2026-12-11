import React from 'react';
import { CheckCircle2 } from 'lucide-react';
import { TABLE_STYLES } from '../presets/stylePresets';

export default function TableStylePicker({ selectedId, onSelect }) {
  return (
    <div className="space-y-3">
      <div className="flex items-center justify-between">
        <label className="text-xs font-bold text-slate-700 uppercase tracking-wider flex items-center gap-1.5">
          <span>📊</span> Predefined Table Style:
        </label>
        <span className="text-[11px] text-slate-500 font-medium">Click a design to apply to PDF</span>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
        {TABLE_STYLES.map((style) => {
          const isSelected = selectedId === style.id;
          const p = style.preview;

          return (
            <div
              key={style.id}
              onClick={() => onSelect(style.id)}
              className={`p-3 rounded-xl border-2 transition-all cursor-pointer relative text-left group ${
                isSelected
                  ? 'border-blue-600 bg-blue-50/30 shadow-sm ring-1 ring-blue-600'
                  : 'border-slate-200 bg-white hover:border-blue-300 hover:bg-slate-50/60'
              }`}
            >
              {/* Header Title & Selection Badge */}
              <div className="flex items-center justify-between mb-2">
                <div className="flex items-center gap-1.5">
                  <span className="font-semibold text-xs text-slate-800">{style.name}</span>
                  {style.tag && (
                    <span className="px-1.5 py-0.5 text-[9px] font-semibold bg-slate-100 text-slate-600 rounded">
                      {style.tag}
                    </span>
                  )}
                </div>
                {isSelected ? (
                  <CheckCircle2 className="w-4 h-4 text-blue-600 flex-shrink-0" />
                ) : (
                  <div className="w-4 h-4 rounded-full border border-slate-300 group-hover:border-blue-400" />
                )}
              </div>

              {/* Mini Table Visual Preview */}
              <div className={`overflow-hidden rounded ${p.border} my-1.5`}>
                <table className="w-full border-collapse">
                  <thead>
                    <tr className={p.headerBg}>
                      <th className={p.cellPadding}>Metric</th>
                      <th className={p.cellPadding}>Method</th>
                      <th className={p.cellPadding}>Result</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr className={p.rowEven}>
                      <td className={p.cellPadding}>Mean</td>
                      <td className={p.cellPadding}>Impute</td>
                      <td className={p.cellPadding}>27.5</td>
                    </tr>
                    <tr className={p.rowOdd}>
                      <td className={p.cellPadding}>Median</td>
                      <td className={p.cellPadding}>Order</td>
                      <td className={p.cellPadding}>30.0</td>
                    </tr>
                  </tbody>
                </table>
              </div>

              <p className="text-[10px] text-slate-500 mt-1 leading-tight">{style.description}</p>
            </div>
          );
        })}
      </div>
    </div>
  );
}
