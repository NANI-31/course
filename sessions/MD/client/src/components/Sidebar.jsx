import React from 'react';
import { 
  FileUp, 
  Palette, 
  Sparkles, 
  FileText, 
  FolderDown, 
  CheckCircle2, 
  Layers,
  SlidersHorizontal,
  FileEdit
} from 'lucide-react';
import { TABLE_STYLES, CODE_THEMES, ACCENT_COLORS } from '../presets/stylePresets';

export default function Sidebar({ 
  activeTab, 
  onTabChange, 
  fileCount, 
  format, 
  tableStyle, 
  codeTheme, 
  accentColor,
  destFolder
}) {
  const activeTable = TABLE_STYLES.find(t => t.id === tableStyle) || TABLE_STYLES[0];
  const activeCode = CODE_THEMES.find(c => c.id === codeTheme) || CODE_THEMES[0];
  const activeAccent = ACCENT_COLORS.find(a => a.id === accentColor) || ACCENT_COLORS[0];

  return (
    <aside className="w-64 sm:w-72 bg-white border-r border-slate-200/90 flex flex-col flex-shrink-0 select-none">
      
      {/* Brand Header */}
      <div className="p-5 border-b border-slate-200/80 flex items-center gap-3">
        <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-blue-600 to-indigo-600 flex items-center justify-center text-white shadow-md shadow-blue-500/20">
          <FileText className="w-5 h-5" />
        </div>
        <div>
          <div className="flex items-center gap-1.5">
            <span className="font-extrabold text-slate-900 text-base tracking-tight">DocuConvert</span>
            <span className="text-[10px] font-bold px-1.5 py-0.2 bg-blue-50 text-blue-700 rounded border border-blue-200">v2.0</span>
          </div>
          <p className="text-[11px] text-slate-400 font-medium">Pandoc PDF & Word Studio</p>
        </div>
      </div>

      {/* Navigation Sections */}
      <nav className="p-4 space-y-1.5 flex-1">
        <div className="text-[10px] font-bold uppercase tracking-wider text-slate-400 px-3 py-1">
          Workspace
        </div>

        {/* 1. Convert Tab Button */}
        <button
          type="button"
          onClick={() => onTabChange('convert')}
          className={`w-full flex items-center justify-between px-3.5 py-3 rounded-xl font-semibold text-sm transition-all text-left ${
            activeTab === 'convert'
              ? 'bg-blue-50 text-blue-700 font-bold shadow-sm ring-1 ring-blue-200'
              : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
          }`}
        >
          <div className="flex items-center gap-3">
            <FileUp className={`w-4 h-4 ${activeTab === 'convert' ? 'text-blue-600' : 'text-slate-400'}`} />
            <span>Convert</span>
          </div>
          {fileCount > 0 && (
            <span className="bg-blue-600 text-white text-[11px] font-bold px-2 py-0.5 rounded-full">
              {fileCount}
            </span>
          )}
        </button>

        {/* 2. Customize Tab Button */}
        <button
          type="button"
          onClick={() => onTabChange('customize')}
          className={`w-full flex items-center justify-between px-3.5 py-3 rounded-xl font-semibold text-sm transition-all text-left ${
            activeTab === 'customize'
              ? 'bg-blue-50 text-blue-700 font-bold shadow-sm ring-1 ring-blue-200'
              : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
          }`}
        >
          <div className="flex items-center gap-3">
            <Palette className={`w-4 h-4 ${activeTab === 'customize' ? 'text-blue-600' : 'text-slate-400'}`} />
            <span>Customize</span>
          </div>
          <span className="text-[10px] font-semibold text-indigo-600 bg-indigo-50 px-2 py-0.5 rounded border border-indigo-100">
            Presets
          </span>
        </button>

        {/* 3. Live Editor Tab Button */}
        <button
          type="button"
          onClick={() => onTabChange('editor')}
          className={`w-full flex items-center justify-between px-3.5 py-3 rounded-xl font-semibold text-sm transition-all text-left ${
            activeTab === 'editor'
              ? 'bg-blue-50 text-blue-700 font-bold shadow-sm ring-1 ring-blue-200'
              : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
          }`}
        >
          <div className="flex items-center gap-3">
            <FileEdit className={`w-4 h-4 ${activeTab === 'editor' ? 'text-blue-600' : 'text-slate-400'}`} />
            <span>Live Editor</span>
          </div>
          <span className="text-[10px] font-semibold text-emerald-600 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-100">
            Write
          </span>
        </button>

        {/* Active Styles Summary Card */}
        <div className="pt-6">
          <div className="text-[10px] font-bold uppercase tracking-wider text-slate-400 px-3 py-1 mb-1.5 flex items-center justify-between">
            <span>Active Settings</span>
            <SlidersHorizontal className="w-3 h-3 text-slate-400" />
          </div>

          <div className="bg-slate-50 border border-slate-200/90 rounded-xl p-3 space-y-2.5 text-xs text-left">
            <div>
              <span className="text-slate-400 block text-[10px] uppercase font-bold">Format</span>
              <span className="font-semibold text-slate-800 uppercase">{format} Document</span>
            </div>

            <div>
              <span className="text-slate-400 block text-[10px] uppercase font-bold">Table Design</span>
              <span className="font-semibold text-slate-800 flex items-center gap-1.5">
                <span className="w-1.5 h-1.5 rounded-full bg-blue-600" />
                {activeTable.name}
              </span>
            </div>

            <div>
              <span className="text-slate-400 block text-[10px] uppercase font-bold">Code Theme</span>
              <span className="font-semibold text-slate-800 flex items-center gap-1.5">
                <span className="w-1.5 h-1.5 rounded-full bg-indigo-600" />
                {activeCode.name}
              </span>
            </div>

            <div>
              <span className="text-slate-400 block text-[10px] uppercase font-bold">Accent Color</span>
              <span className="font-semibold text-slate-800 flex items-center gap-1.5">
                <span className={`w-2.5 h-2.5 rounded-full ${activeAccent.bgClass}`} />
                {activeAccent.name}
              </span>
            </div>
          </div>
        </div>
      </nav>

      {/* Footer / Server Indicator */}
      <div className="p-4 border-t border-slate-200/80 bg-slate-50/70 text-left">
        <div className="flex items-center gap-2 text-xs">
          <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse" />
          <span className="font-semibold text-slate-700">Backend Server Online</span>
        </div>
        <p className="text-[11px] text-slate-400 font-mono mt-0.5 truncate" title={destFolder}>
          📁 {destFolder}
        </p>
      </div>

    </aside>
  );
}
