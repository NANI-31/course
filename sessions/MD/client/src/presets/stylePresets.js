export const TABLE_STYLES = [
  {
    id: 'modern_striped',
    name: 'Modern Striped',
    description: 'Alternating subtle rows with tinted header & soft borders',
    tag: 'Recommended',
    preview: {
      headerBg: 'bg-blue-50 text-blue-900 border-b border-blue-200 font-semibold',
      rowEven: 'bg-white',
      rowOdd: 'bg-slate-50/80',
      border: 'border border-slate-200',
      cellPadding: 'px-2 py-1 text-[11px]'
    }
  },
  {
    id: 'minimal_clean',
    name: 'Minimalist Grid',
    description: 'Ultra-clean with top & bottom borders, zero vertical lines',
    tag: 'Clean',
    preview: {
      headerBg: 'bg-white text-slate-800 border-b-2 border-slate-300 font-bold',
      rowEven: 'bg-white border-b border-slate-100',
      rowOdd: 'bg-white border-b border-slate-100',
      border: 'border-t-2 border-b-2 border-slate-300',
      cellPadding: 'px-2 py-1 text-[11px]'
    }
  },
  {
    id: 'executive_navy',
    name: 'Executive Dark',
    description: 'High-contrast navy header with crisp divider lines',
    tag: 'Formal',
    preview: {
      headerBg: 'bg-slate-900 text-white font-semibold',
      rowEven: 'bg-white border-b border-slate-200',
      rowOdd: 'bg-slate-50 border-b border-slate-200',
      border: 'border border-slate-300',
      cellPadding: 'px-2 py-1 text-[11px]'
    }
  },
  {
    id: 'academic_bordered',
    name: 'Academic Boxed',
    description: 'Full cell borders with gray header for dense scientific data',
    tag: 'Compact',
    preview: {
      headerBg: 'bg-slate-100 text-slate-800 font-bold border border-slate-300',
      rowEven: 'bg-white border border-slate-300',
      rowOdd: 'bg-white border border-slate-300',
      border: 'border border-slate-300',
      cellPadding: 'px-2 py-1 text-[11px]'
    }
  }
];

export const CODE_THEMES = [
  {
    id: 'one_dark',
    name: 'One Dark Pro',
    description: 'Sleek dark theme with soft syntax highlights',
    bg: 'bg-slate-900 text-slate-100 border-slate-800',
    keywordColor: 'text-purple-400',
    stringColor: 'text-emerald-400',
    funcColor: 'text-blue-400'
  },
  {
    id: 'github_light',
    name: 'GitHub Light',
    description: 'Clean light background with subtle outline',
    bg: 'bg-slate-50 text-slate-800 border-slate-200',
    keywordColor: 'text-rose-600',
    stringColor: 'text-blue-600',
    funcColor: 'text-purple-600'
  },
  {
    id: 'dracula',
    name: 'Dracula Night',
    description: 'Vibrant contrast with purple-tinted container',
    bg: 'bg-[#21222c] text-[#f8f8f2] border-[#44475a]',
    keywordColor: 'text-[#ff79c6]',
    stringColor: 'text-[#f1fa8c]',
    funcColor: 'text-[#50fa7b]'
  }
];

export const ACCENT_COLORS = [
  { id: 'blue', name: 'Tech Blue', hex: '#2563eb', bgClass: 'bg-blue-600', ringClass: 'ring-blue-500' },
  { id: 'indigo', name: 'Deep Indigo', hex: '#4f46e5', bgClass: 'bg-indigo-600', ringClass: 'ring-indigo-500' },
  { id: 'emerald', name: 'Forest Emerald', hex: '#059669', bgClass: 'bg-emerald-600', ringClass: 'ring-emerald-500' },
  { id: 'purple', name: 'Royal Purple', hex: '#9333ea', bgClass: 'bg-purple-600', ringClass: 'ring-purple-500' },
  { id: 'slate', name: 'Modern Slate', hex: '#334155', bgClass: 'bg-slate-700', ringClass: 'ring-slate-600' }
];
