import React from 'react';

export default function ProgressBar({ progress, label, visible }) {
  if (!visible) return null;

  return (
    <div className="mt-5 text-left transition-all">
      <div className="bg-slate-200 rounded-full h-2.5 overflow-hidden mb-2">
        <div
          className="bg-gradient-to-r from-blue-500 to-indigo-600 h-full rounded-full transition-all duration-300 ease-out"
          style={{ width: `${progress}%` }}
        />
      </div>
      <div className="flex justify-between text-xs text-slate-500 font-medium">
        <span>{label}</span>
        <span className="font-bold text-slate-700">{Math.round(progress)}%</span>
      </div>
    </div>
  );
}
