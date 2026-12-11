import React, { useState, useEffect } from 'react';
import confetti from 'canvas-confetti';
import { 
  FileText, 
  Settings2, 
  Sparkles, 
  FolderDown, 
  ArrowRight, 
  Check, 
  AlertCircle,
  Palette,
  FileUp,
  Layers,
  Sliders,
  ChevronRight,
  FileEdit
} from 'lucide-react';

import Sidebar from './components/Sidebar';
import DocumentPreview from './components/DocumentPreview';
import MarkdownEditor from './components/MarkdownEditor';
import DropZone from './components/DropZone';
import FileList from './components/FileList';
import BatchOptions from './components/BatchOptions';
import TableStylePicker from './components/TableStylePicker';
import CodeThemePicker from './components/CodeThemePicker';
import ProgressBar from './components/ProgressBar';
import { ACCENT_COLORS, TABLE_STYLES, CODE_THEMES } from './presets/stylePresets';

export default function App() {
  // Navigation: 'convert' | 'customize'
  const [activeTab, setActiveTab] = useState('convert');

  // Conversion state & files
  const [selectedFiles, setSelectedFiles] = useState([]);
  const [format, setFormat] = useState('pdf');
  const [template, setTemplate] = useState('modern');
  const [tableStyle, setTableStyle] = useState('modern_striped');
  const [codeTheme, setCodeTheme] = useState('one_dark');
  const [accentColor, setAccentColor] = useState('blue');
  const [destFolder, setDestFolder] = useState('Downloads/pandoc_md_to_pdf');
  const [batchMode, setBatchMode] = useState('zip');

  // Conversion execution
  const [converting, setConverting] = useState(false);
  const [progress, setProgress] = useState({ visible: false, percent: 0, text: '' });
  const [status, setStatus] = useState({ visible: false, type: '', message: '', details: null });

  // Fetch server destination folder on mount
  useEffect(() => {
    fetch('/destination-info')
      .then((res) => res.json())
      .then((data) => {
        if (data && data.defaultFolder) {
          setDestFolder(data.defaultFolder);
        }
      })
      .catch(() => {
        // Fallback default
      });
  }, []);

  const handleFilesAdded = (newFiles) => {
    const mdFiles = newFiles.filter(
      (f) => f.name.toLowerCase().endsWith('.md') || f.type === 'text/markdown'
    );

    if (mdFiles.length === 0 && newFiles.length > 0) {
      setStatus({
        visible: true,
        type: 'error',
        message: 'Please select valid Markdown (.md) files.'
      });
      return;
    }

    setSelectedFiles((prev) => {
      const next = [...prev];
      for (const file of mdFiles) {
        if (!next.some((f) => f.name === file.name && f.size === file.size)) {
          next.push(file);
        }
      }
      return next;
    });

    setStatus({ visible: false, type: '', message: '' });
  };

  const removeFile = (index) => {
    setSelectedFiles((prev) => prev.filter((_, idx) => idx !== index));
  };

  const clearFiles = () => {
    setSelectedFiles([]);
    setStatus({ visible: false, type: '', message: '' });
  };

  const downloadBlob = (blob, filename) => {
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  };

  const triggerConfetti = () => {
    try {
      confetti({
        particleCount: 75,
        spread: 65,
        origin: { y: 0.8 }
      });
    } catch {
      // Ignore if confetti fails
    }
  };

  const startConversion = async () => {
    if (selectedFiles.length === 0) {
      setStatus({
        visible: true,
        type: 'error',
        message: 'Please select at least one Markdown (.md) file.'
      });
      return;
    }

    setConverting(true);
    setStatus({ visible: false, type: '', message: '' });

    const count = selectedFiles.length;
    const mode = count > 1 ? batchMode : 'single';

    try {
      // SCENARIO 1: Multiple files, Individual sequential downloads
      if (count > 1 && mode === 'individual') {
        setProgress({ visible: true, percent: 0, text: `Starting conversion of ${count} files...` });

        for (let i = 0; i < count; i++) {
          const file = selectedFiles[i];
          const pct = Math.round((i / count) * 100);
          setProgress({
            visible: true,
            percent: pct,
            text: `Converting file ${i + 1} of ${count}: ${file.name}...`
          });

          const formData = new FormData();
          formData.append('markdown', file);
          formData.append('format', format);
          formData.append('template', template);
          formData.append('tableStyle', tableStyle);
          formData.append('codeTheme', codeTheme);
          formData.append('accentColor', accentColor);
          formData.append('mode', 'single');
          formData.append('destinationFolder', destFolder);

          const res = await fetch('/convert', {
            method: 'POST',
            body: formData
          });

          if (!res.ok) {
            throw new Error(`Failed on "${file.name}": ${await res.text()}`);
          }

          const blob = await res.blob();
          const ext = format === 'pdf' ? '.pdf' : '.docx';
          const downloadName = file.name.replace(/\.md$/i, ext);
          downloadBlob(blob, downloadName);

          await new Promise((r) => setTimeout(r, 600));
        }

        setProgress({ visible: true, percent: 100, text: 'Done!' });
        triggerConfetti();
        setStatus({
          visible: true,
          type: 'success',
          message: `All ${count} files converted successfully!`,
          details: { folder: destFolder }
        });

      } else {
        // SCENARIO 2: Single file, ZIP batch, or Merged file
        const actionLabel = mode === 'merge' ? 'Merging and converting' : 'Converting';
        setProgress({
          visible: true,
          percent: 30,
          text: `${actionLabel} ${count > 1 ? `${count} files` : 'your file'}...`
        });

        const formData = new FormData();
        selectedFiles.forEach((file) => formData.append('markdown', file));
        formData.append('format', format);
        formData.append('template', template);
        formData.append('tableStyle', tableStyle);
        formData.append('codeTheme', codeTheme);
        formData.append('accentColor', accentColor);
        formData.append('mode', mode);
        formData.append('destinationFolder', destFolder);

        setProgress({ visible: true, percent: 55, text: 'Rendering document with custom styling...' });

        const res = await fetch('/convert', {
          method: 'POST',
          body: formData
        });

        if (!res.ok) {
          throw new Error(await res.text());
        }

        setProgress({ visible: true, percent: 85, text: 'Finalizing document download...' });

        const blob = await res.blob();
        const ext = format === 'pdf' ? '.pdf' : '.docx';

        let downloadName = '';
        if (count === 1) {
          downloadName = selectedFiles[0].name.replace(/\.md$/i, ext);
        } else if (mode === 'merge') {
          downloadName = `combined_document${ext}`;
        } else {
          downloadName = `converted_documents_${format}.zip`;
        }

        downloadBlob(blob, downloadName);
        setProgress({ visible: true, percent: 100, text: 'Done!' });
        triggerConfetti();

        setStatus({
          visible: true,
          type: 'success',
          message: 'Conversion complete!',
          details: {
            filename: downloadName,
            folder: destFolder
          }
        });
      }
    } catch (err) {
      setStatus({
        visible: true,
        type: 'error',
        message: 'Conversion failed: ' + err.message
      });
    } finally {
      setConverting(false);
      setTimeout(() => {
        setProgress((prev) => ({ ...prev, visible: false }));
      }, 3500);
    }
  };

  const getButtonText = () => {
    const ext = format.toUpperCase();
    const count = selectedFiles.length;
    if (count === 0) return `Convert to ${ext}`;
    if (count === 1) return `Convert 1 File to ${ext}`;
    if (batchMode === 'merge') return `Merge ${count} Files into 1 ${ext}`;
    if (batchMode === 'zip') return `Convert ${count} Files to ${ext} (ZIP Archive)`;
    return `Convert ${count} Files to ${ext} (Individual)`;
  };

  const handleDirectConvert = async (content, filename) => {
    if (!content.trim()) return;
    setConverting(true);
    setStatus({ visible: false, type: '', message: '' });

    try {
      const file = new File([content], filename, { type: 'text/markdown' });
      const formData = new FormData();
      formData.append('markdown', file);
      formData.append('format', format);
      formData.append('template', template);
      formData.append('tableStyle', tableStyle);
      formData.append('codeTheme', codeTheme);
      formData.append('accentColor', accentColor);
      formData.append('mode', 'single');
      formData.append('destinationFolder', destFolder);

      const res = await fetch('/convert', {
        method: 'POST',
        body: formData
      });

      if (!res.ok) {
        throw new Error(await res.text());
      }

      const blob = await res.blob();
      const ext = format === 'pdf' ? '.pdf' : '.docx';
      const downloadName = filename.replace(/\.md$/i, ext);

      downloadBlob(blob, downloadName);
      triggerConfetti();

      setStatus({
        visible: true,
        type: 'success',
        message: `"${downloadName}" converted and downloaded successfully!`,
        details: {
          filename: downloadName,
          folder: destFolder
        }
      });
    } catch (err) {
      setStatus({
        visible: true,
        type: 'error',
        message: 'Conversion failed: ' + err.message
      });
    } finally {
      setConverting(false);
    }
  };

  const handleAddToQueue = (file) => {
    setSelectedFiles((prev) => [...prev, file]);
    setActiveTab('convert');
    setStatus({
      visible: true,
      type: 'success',
      message: `"${file.name}" added to conversion queue!`
    });
  };

  const activeTableName = (TABLE_STYLES.find(t => t.id === tableStyle) || TABLE_STYLES[0]).name;
  const activeCodeName = (CODE_THEMES.find(c => c.id === codeTheme) || CODE_THEMES[0]).name;

  return (
    <div className="min-h-screen w-full flex bg-slate-50 text-slate-800 antialiased font-sans">
      
      {/* 1. Left Sidebar Navigation */}
      <Sidebar
        activeTab={activeTab}
        onTabChange={setActiveTab}
        fileCount={selectedFiles.length}
        format={format}
        tableStyle={tableStyle}
        codeTheme={codeTheme}
        accentColor={accentColor}
        destFolder={destFolder}
      />

      {/* 2. Main Full-Width Content View */}
      <div className="flex-1 flex flex-col min-h-screen overflow-x-hidden">
        
        {/* Top Navbar */}
        <header className="bg-white border-b border-slate-200/90 px-6 sm:px-8 py-4 flex items-center justify-between">
          <div>
            <h1 className="text-xl sm:text-2xl font-extrabold text-slate-900 tracking-tight flex items-center gap-2">
              {activeTab === 'convert' ? (
                <>
                  <FileUp className="w-5 h-5 text-blue-600" />
                  <span>Document Converter</span>
                </>
              ) : activeTab === 'customize' ? (
                <>
                  <Palette className="w-5 h-5 text-blue-600" />
                  <span>Style Studio & Element Customizer</span>
                </>
              ) : (
                <>
                  <FileEdit className="w-5 h-5 text-blue-600" />
                  <span>Live Markdown Text Editor</span>
                </>
              )}
            </h1>
            <p className="text-xs text-slate-400 mt-0.5">
              {activeTab === 'convert'
                ? 'Queue Markdown files and export to customized PDF or Word documents'
                : activeTab === 'customize'
                ? 'Visually select table designs, code themes, and accent colors with live A4 preview'
                : 'Split full-screen Markdown editor with real-time styled preview and 1-click conversion'}
            </p>
          </div>

          <div className="flex items-center gap-3">
            {/* Quick Format Toggle */}
            <div className="flex items-center bg-slate-100 p-1 rounded-xl border border-slate-200">
              <button
                type="button"
                onClick={() => setFormat('pdf')}
                className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-all ${
                  format === 'pdf'
                    ? 'bg-white text-blue-700 shadow-xs'
                    : 'text-slate-500 hover:text-slate-800'
                }`}
              >
                PDF
              </button>
              <button
                type="button"
                onClick={() => setFormat('docx')}
                className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-all ${
                  format === 'docx'
                    ? 'bg-white text-blue-700 shadow-xs'
                    : 'text-slate-500 hover:text-slate-800'
                }`}
              >
                DOCX
              </button>
            </div>

            {/* If in customize tab and files are queued, show button to jump to convert */}
            {activeTab === 'customize' && selectedFiles.length > 0 && (
              <button
                type="button"
                onClick={() => setActiveTab('convert')}
                className="hidden sm:inline-flex items-center gap-1.5 px-3.5 py-1.5 bg-blue-600 hover:bg-blue-700 text-white rounded-xl text-xs font-semibold shadow-sm transition-all"
              >
                <span>Convert ({selectedFiles.length})</span>
                <ArrowRight className="w-3.5 h-3.5" />
              </button>
            )}
          </div>
        </header>

        {/* Dynamic View Body */}
        <div className="flex-1 p-6 sm:p-8 max-w-7xl w-full mx-auto">
          
          {/* TAB 1: CONVERT VIEW */}
          {activeTab === 'convert' && (
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
              
              {/* Primary Column: Files & Conversion Flow */}
              <div className="lg:col-span-8 space-y-5">
                
                {/* Drag and Drop Zone */}
                <DropZone onFilesAdded={handleFilesAdded} />

                {/* Selected Files Tray */}
                <FileList
                  files={selectedFiles}
                  onRemove={removeFile}
                  onClear={clearFiles}
                  onAddMoreTrigger={() => {
                    const input = document.querySelector('input[type="file"]');
                    if (input) input.click();
                  }}
                />

                {/* Multi-File Batch Options */}
                <BatchOptions
                  mode={batchMode}
                  onChange={setBatchMode}
                  count={selectedFiles.length}
                />

                {/* Convert Action Button */}
                <button
                  id="convertBtn"
                  onClick={startConversion}
                  disabled={converting || selectedFiles.length === 0}
                  className="w-full py-4 px-6 bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 active:scale-[0.99] text-white font-semibold text-base rounded-xl shadow-md shadow-blue-500/25 hover:shadow-lg hover:shadow-blue-500/35 transition-all flex items-center justify-center gap-2 cursor-pointer disabled:from-slate-400 disabled:to-slate-400 disabled:shadow-none disabled:cursor-not-allowed"
                >
                  <span>{converting ? 'Processing Documents...' : getButtonText()}</span>
                  {!converting && <ArrowRight className="w-4 h-4" />}
                </button>

                {/* Progress Tracker */}
                <ProgressBar
                  progress={progress.percent}
                  label={progress.text}
                  visible={progress.visible}
                />

                {/* Status Alert Banner */}
                {status.visible && (
                  <div
                    className={`mt-4 text-sm leading-relaxed text-left p-4 rounded-xl border transition-all shadow-sm ${
                      status.type === 'success'
                        ? 'bg-emerald-50 text-emerald-900 border-emerald-200'
                        : 'bg-rose-50 text-rose-900 border-rose-200'
                    }`}
                  >
                    <div className="font-bold flex items-center gap-2">
                      {status.type === 'success' ? (
                        <Check className="w-5 h-5 text-emerald-700" />
                      ) : (
                        <AlertCircle className="w-5 h-5 text-rose-700" />
                      )}
                      <span>{status.message}</span>
                    </div>

                    {status.details && (
                      <div className="mt-2 text-xs space-y-1 pl-7">
                        {status.details.filename && (
                          <div>
                            Downloaded:{' '}
                            <code className="bg-emerald-100/70 px-1.5 py-0.5 rounded text-emerald-900 font-mono font-semibold">
                              {status.details.filename}
                            </code>
                          </div>
                        )}
                        {status.details.folder && (
                          <div>
                            Saved to folder:{' '}
                            <code className="bg-emerald-100/70 px-1.5 py-0.5 rounded text-emerald-900 font-mono">
                              {status.details.folder}
                            </code>
                          </div>
                        )}
                      </div>
                    )}
                  </div>
                )}

              </div>

              {/* Side Column: Settings & Active Style Card */}
              <div className="lg:col-span-4 space-y-5 text-left">
                
                {/* Visual Style Summary Card */}
                <div className="bg-gradient-to-br from-blue-50/70 to-indigo-50/50 border border-blue-200/90 rounded-2xl p-5 shadow-xs">
                  <div className="flex items-center justify-between mb-3">
                    <span className="text-xs font-bold text-blue-900 uppercase tracking-wider flex items-center gap-1.5">
                      <Sparkles className="w-4 h-4 text-blue-600" /> Visual Styling
                    </span>
                    <button
                      type="button"
                      onClick={() => setActiveTab('customize')}
                      className="text-xs font-bold text-blue-600 hover:text-blue-800 flex items-center gap-0.5 hover:underline"
                    >
                      <span>Customize</span>
                      <ChevronRight className="w-3.5 h-3.5" />
                    </button>
                  </div>

                  <div className="space-y-2 text-xs">
                    <div className="flex items-center justify-between py-1 border-b border-blue-100">
                      <span className="text-slate-500 font-medium">Table Style:</span>
                      <span className="font-bold text-slate-800">{activeTableName}</span>
                    </div>
                    <div className="flex items-center justify-between py-1 border-b border-blue-100">
                      <span className="text-slate-500 font-medium">Code Theme:</span>
                      <span className="font-bold text-slate-800">{activeCodeName}</span>
                    </div>
                    <div className="flex items-center justify-between py-1">
                      <span className="text-slate-500 font-medium">Layout Template:</span>
                      <span className="font-bold text-slate-800 capitalize">{template}</span>
                    </div>
                  </div>

                  <button
                    type="button"
                    onClick={() => setActiveTab('customize')}
                    className="w-full mt-4 py-2.5 px-3 bg-white hover:bg-blue-50 text-blue-700 text-xs font-bold rounded-xl border border-blue-200 shadow-2xs transition-all flex items-center justify-center gap-1.5"
                  >
                    <Palette className="w-3.5 h-3.5" />
                    <span>Change Table & Code Styles</span>
                  </button>
                </div>

                {/* Base Layout Template Selection */}
                {format === 'pdf' && (
                  <div className="bg-white border border-slate-200/90 rounded-2xl p-5 shadow-xs">
                    <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-2 flex items-center gap-1.5">
                      <Settings2 className="w-3.5 h-3.5 text-blue-600" /> PDF Style Template:
                    </label>
                    <select
                      value={template}
                      onChange={(e) => setTemplate(e.target.value)}
                      className="w-full py-2.5 px-3.5 border-2 border-slate-200 rounded-xl bg-white text-xs text-slate-700 focus:outline-none focus:border-blue-600 focus:ring-4 focus:ring-blue-100 transition-all cursor-pointer font-medium"
                    >
                      <option value="modern">Modern Tech (Clean, Sans-Serif, Blue Accent)</option>
                      <option value="editorial">Editorial Elegance (Executive Serif, Minimalist)</option>
                    </select>
                  </div>
                )}

                {/* Destination Folder Setting */}
                <div className="bg-white border border-slate-200/90 rounded-2xl p-5 shadow-xs">
                  <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-2">
                    Destination Folder (Saved Locally):
                  </label>
                  <input
                    type="text"
                    value={destFolder}
                    onChange={(e) => setDestFolder(e.target.value)}
                    className="w-full py-2.5 px-3.5 border-2 border-slate-200 rounded-xl bg-white text-xs text-slate-800 placeholder-slate-400 focus:outline-none focus:border-blue-600 focus:ring-4 focus:ring-blue-100 transition-all font-mono"
                    placeholder="Downloads/pandoc_md_to_pdf"
                  />
                  <span className="block text-[11px] text-slate-400 mt-2 flex items-center gap-1">
                    <FolderDown className="w-3.5 h-3.5 flex-shrink-0" />
                    Conversions are automatically placed inside this folder on your computer.
                  </span>
                </div>

              </div>

            </div>
          )}

          {/* TAB 2: CUSTOMIZE VIEW */}
          {activeTab === 'customize' && (
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
              
              {/* Left Column: Visual Selectors */}
              <div className="lg:col-span-6 space-y-6 text-left">
                
                {/* 1. Predefined Table Styles */}
                <div className="bg-white border border-slate-200/90 rounded-2xl p-5 shadow-xs">
                  <TableStylePicker selectedId={tableStyle} onSelect={setTableStyle} />
                </div>

                {/* 2. Code Themes */}
                <div className="bg-white border border-slate-200/90 rounded-2xl p-5 shadow-xs">
                  <CodeThemePicker selectedId={codeTheme} onSelect={setCodeTheme} />
                </div>

                {/* 3. Accent Palette & Base Layout */}
                <div className="bg-white border border-slate-200/90 rounded-2xl p-5 shadow-xs grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <div>
                    <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-2 flex items-center gap-1.5">
                      <Settings2 className="w-3.5 h-3.5 text-blue-600" /> Base Layout:
                    </label>
                    <select
                      value={template}
                      onChange={(e) => setTemplate(e.target.value)}
                      className="w-full py-2.5 px-3 border border-slate-300 rounded-xl bg-white text-xs text-slate-700 focus:outline-none focus:ring-2 focus:ring-blue-500 cursor-pointer"
                    >
                      <option value="modern">Modern Tech (Clean Sans-Serif)</option>
                      <option value="editorial">Editorial Elegance (Executive Serif)</option>
                    </select>
                  </div>

                  <div>
                    <label className="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-2 flex items-center gap-1.5">
                      <Palette className="w-3.5 h-3.5 text-blue-600" /> Accent Color:
                    </label>
                    <div className="flex items-center gap-2 pt-1">
                      {ACCENT_COLORS.map((c) => (
                        <button
                          key={c.id}
                          type="button"
                          onClick={() => setAccentColor(c.id)}
                          className={`w-7 h-7 rounded-full ${c.bgClass} transition-transform ${
                            accentColor === c.id ? 'scale-125 ring-2 ring-offset-2 ' + c.ringClass : 'opacity-70 hover:opacity-100'
                          }`}
                          title={c.name}
                        />
                      ))}
                    </div>
                  </div>
                </div>

                {/* Done Customizing Button */}
                <button
                  type="button"
                  onClick={() => setActiveTab('convert')}
                  className="w-full py-3.5 px-5 bg-blue-600 hover:bg-blue-700 text-white font-semibold text-sm rounded-xl shadow-md transition-all flex items-center justify-center gap-2"
                >
                  <span>Apply Styles & Return to Convert</span>
                  <ArrowRight className="w-4 h-4" />
                </button>

              </div>

              {/* Right Column: Live Document Preview */}
              <div className="lg:col-span-6 sticky top-8">
                <DocumentPreview
                  tableStyle={tableStyle}
                  codeTheme={codeTheme}
                  accentColor={accentColor}
                  template={template}
                />
              </div>

            </div>
          )}

          {/* TAB 3: LIVE MARKDOWN EDITOR VIEW */}
          {activeTab === 'editor' && (
            <MarkdownEditor
              tableStyle={tableStyle}
              codeTheme={codeTheme}
              accentColor={accentColor}
              format={format}
              onDirectConvert={handleDirectConvert}
              onAddToQueue={handleAddToQueue}
              converting={converting}
            />
          )}

        </div>

      </div>

    </div>
  );
}
