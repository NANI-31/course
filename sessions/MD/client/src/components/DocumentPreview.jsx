import React from 'react';
import { Eye, Sparkles } from 'lucide-react';
import { TABLE_STYLES, CODE_THEMES, ACCENT_COLORS } from '../presets/stylePresets';

export default function DocumentPreview({ tableStyle, codeTheme, accentColor, template }) {
  const currentTable = TABLE_STYLES.find(t => t.id === tableStyle) || TABLE_STYLES[0];
  const currentCode = CODE_THEMES.find(c => c.id === codeTheme) || CODE_THEMES[0];
  const currentAccent = ACCENT_COLORS.find(a => a.id === accentColor) || ACCENT_COLORS[0];
  const p = currentTable.preview;

  return (
    <div className="flex flex-col h-full bg-slate-100/80 rounded-2xl p-4 sm:p-6 border border-slate-200">
      
      {/* Preview Header */}
      <div className="flex items-center justify-between pb-3 mb-4 border-b border-slate-200 text-left">
        <div className="flex items-center gap-2">
          <Eye className="w-4 h-4 text-blue-600" />
          <span className="font-bold text-xs uppercase tracking-wider text-slate-800">
            Live Document Page Preview (A4)
          </span>
        </div>
        <span className="text-[11px] font-semibold text-slate-500 bg-white px-2 py-0.5 rounded border border-slate-200 shadow-2xs">
          {template === 'editorial' ? 'Serif Typography' : 'Sans-Serif Modern'}
        </span>
      </div>

      {/* Realistic Simulated Paper Sheet */}
      <div className="flex-1 bg-white rounded-xl shadow-lg shadow-slate-300/40 border border-slate-200/90 p-6 sm:p-8 text-left overflow-y-auto custom-scrollbar font-sans">
        
        {/* Sample Title with Accent Color */}
        <h1 
          className="text-xl sm:text-2xl font-black pb-2 mb-3 border-b-2"
          style={{ 
            color: currentAccent.hex, 
            borderColor: currentAccent.hex + '33',
            fontFamily: template === 'editorial' ? 'Georgia, serif' : 'inherit'
          }}
        >
          Data Preparation & Imputation
        </h1>

        <p className="text-xs text-slate-600 mb-4 leading-relaxed">
          In real-world machine learning pipelines, preprocessing handles missing values, categorical encoding, and feature standardization prior to model fitting.
        </p>

        {/* Sample Heading */}
        <h2 
          className="text-sm font-bold mb-2 flex items-center gap-1.5"
          style={{ color: currentAccent.hex }}
        >
          <span>####</span> 1. Comparison of Imputation Strategies
        </h2>

        {/* Dynamically Styled Table Preview */}
        <div className={`overflow-hidden rounded ${p.border} mb-5`}>
          <table className="w-full border-collapse">
            <thead>
              <tr className={p.headerBg}>
                <th className={p.cellPadding}>Technique</th>
                <th className={p.cellPadding}>Use Case</th>
                <th className={p.cellPadding}>Scikit-Learn Implementation</th>
              </tr>
            </thead>
            <tbody>
              <tr className={p.rowEven}>
                <td className={`${p.cellPadding} font-semibold text-slate-800`}>Mean Imputation</td>
                <td className={p.cellPadding}>Normally distributed features</td>
                <td className={p.cellPadding}><code>SimpleImputer(strategy="mean")</code></td>
              </tr>
              <tr className={p.rowOdd}>
                <td className={`${p.cellPadding} font-semibold text-slate-800`}>Median Imputation</td>
                <td className={p.cellPadding}>Skewed features with outliers</td>
                <td className={p.cellPadding}><code>SimpleImputer(strategy="median")</code></td>
              </tr>
              <tr className={p.rowEven}>
                <td className={`${p.cellPadding} font-semibold text-slate-800`}>Mode Imputation</td>
                <td className={p.cellPadding}>Categorical discrete columns</td>
                <td className={p.cellPadding}><code>SimpleImputer(strategy="most_frequent")</code></td>
              </tr>
            </tbody>
          </table>
        </div>

        {/* Sample Code Block with Active Code Theme */}
        <h3 className="text-xs font-bold text-slate-700 mb-1.5">
          Implementation Example:
        </h3>
        <div className={`p-3 rounded-lg border font-mono text-[11px] leading-relaxed overflow-x-auto ${currentCode.bg}`}>
          <div>
            <span className={currentCode.keywordColor}>import</span> pandas <span className={currentCode.keywordColor}>as</span> pd
          </div>
          <div>
            <span className={currentCode.keywordColor}>from</span> sklearn.impute <span className={currentCode.keywordColor}>import</span> SimpleImputer
          </div>
          <div className="mt-1 text-slate-400"># Instantiate median imputer for robust imputation</div>
          <div>
            imputer = <span className={currentCode.funcColor}>SimpleImputer</span>(strategy=<span className={currentCode.stringColor}>"median"</span>)
          </div>
          <div>
            df[<span className={currentCode.stringColor}>"Age"</span>] = imputer.<span className={currentCode.funcColor}>fit_transform</span>(df[[<span className={currentCode.stringColor}>"Age"</span>]])
          </div>
        </div>

      </div>

      <div className="mt-3 text-right">
        <span className="text-[11px] text-slate-400 italic">
          * This is an exact preview of how your Markdown elements will render in the generated PDF.
        </span>
      </div>

    </div>
  );
}
