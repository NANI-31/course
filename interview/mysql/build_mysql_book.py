import os
import sys
import re
import time
import shutil
import subprocess
import pymupdf

def main():
    root = r'd:\Data\Github\course\mysql\concepts'
    output_pdf = r'd:\Data\Github\course\mysql\mysql_complete_reference.pdf'
    downloads_pdf = r'C:\Users\Chowd\Downloads\pandoc_md_to_pdf\mysql_complete_reference.pdf'
    css_template = r'd:\Data\Github\course\conversion\templates\modern.css'
    chrome_path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
    
    temp_dir = r'd:\Data\Github\course\conversion\build_temp'
    os.makedirs(temp_dir, exist_ok=True)
    
    body_md = os.path.join(temp_dir, 'mysql_body.md')
    body_html = os.path.join(temp_dir, 'mysql_body.html')
    body_pdf = os.path.join(temp_dir, 'mysql_body.pdf')
    front_html = os.path.join(temp_dir, 'frontmatter.html')
    front_pdf = os.path.join(temp_dir, 'frontmatter.pdf')
    body_css_path = os.path.join(temp_dir, 'body_modern.css')

    print("Step 1: Discovering all 53 topics across 8 phases...")
    phases = sorted(
        [p for p in os.listdir(root) if os.path.isdir(os.path.join(root, p))],
        key=lambda x: int(x.split('Phase ')[1].split(' -')[0])
    )

    topic_catalog = []
    total_files = 0
    for p in phases:
        p_path = os.path.join(root, p)
        phase_num = int(p.split('Phase ')[1].split(' -')[0])
        phase_name = p.split(' - ')[1] if ' - ' in p else p
        
        t_dirs = [d for d in os.listdir(p_path) if os.path.isdir(os.path.join(p_path, d))]
        t_dirs.sort(key=lambda x: int(x.split('.')[0]) if x.split('.')[0].isdigit() else 999)
        
        for t in t_dirs:
            t_num = int(t.split('.')[0])
            t_title = t.split('. ', 1)[1] if '. ' in t else t
            t_path = os.path.join(p_path, t)
            
            md_files = sorted(
                [f for f in os.listdir(t_path) if f.endswith('.md')],
                key=lambda x: [int(c) if c.isdigit() else c for c in x.split('.') if c.strip()]
            )
            total_files += len(md_files)
            
            topic_catalog.append({
                'phase_num': phase_num,
                'phase_name': phase_name,
                'topic_num': t_num,
                'topic_title': t_title,
                'files': [os.path.join(t_path, f) for f in md_files]
            })

    print(f"Cataloged {len(topic_catalog)} topics ({total_files} files) across {len(phases)} phases.")

    # Check if compiled body PDF already exists to avoid re-rendering 787 pages
    if os.path.exists(body_pdf) and os.path.getsize(body_pdf) > 20 * 1024 * 1024:
        print(f"Step 2-4: Reusing existing compiled body PDF: {body_pdf} ({os.path.getsize(body_pdf)/(1024*1024):.2f} MB)")
    else:
        # Step 2: Merge Markdown body (pure content, no front matter)
        print("Step 2: Merging all Markdown content into mysql_body.md...")
        with open(body_md, 'w', encoding='utf-8') as out_f:
            for idx, item in enumerate(topic_catalog):
                t_num = item['topic_num']
                t_title = item['topic_title']
                p_name = item['phase_name']
                p_num = item['phase_num']
                
                # Start topic with page break unless it's the very first topic
                page_break_tag = '<div class="topic-break"></div>\n\n' if idx > 0 else ''
                
                out_f.write(f"""{page_break_tag}<div class="topic-banner-wrapper">
<div class="topic-phase-tag">Phase {p_num} &bull; {p_name}</div>
<h2 class="topic-name-heading">Topic {t_num}. {t_title}</h2>
</div>\n\n""")
                
                for f_path in item['files']:
                    with open(f_path, 'r', encoding='utf-8') as in_f:
                        out_f.write(in_f.read() + "\n\n")

        print(f"Merged Markdown body size: {os.path.getsize(body_md) / (1024*1024):.2f} MB.")

        # Prepare Body CSS
        base_css = ""
        if os.path.exists(css_template):
            with open(css_template, 'r', encoding='utf-8') as f:
                base_css = f.read()

        body_css_addon = """
.topic-break {
    page-break-before: always;
    break-before: page;
    margin-top: 0;
    padding-top: 5px;
}
.topic-banner-wrapper {
    background: #f8fafc;
    border-left: 4px solid #2563eb;
    border-radius: 0 8px 8px 0;
    padding: 10px 14px;
    margin-bottom: 20px;
    margin-top: 10px;
}
.topic-phase-tag {
    font-size: 8.5pt;
    font-weight: 700;
    color: #2563eb;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}
.topic-name-heading {
    font-size: 19pt;
    font-weight: 800;
    color: #0f172a;
    margin: 2px 0 0 0;
    border-bottom: none !important;
    padding-bottom: 0 !important;
}
"""
        with open(body_css_path, 'w', encoding='utf-8') as f:
            f.write(base_css + "\n" + body_css_addon)

        # Step 3: Compile Body Markdown -> HTML via Pandoc
        print("Step 3: Compiling Markdown body to HTML via Pandoc...")
        t0 = time.time()
        subprocess.run([
            'pandoc', body_md, '-s', '-c', body_css_path, '-o', body_html
        ], check=True)
        print(f"Pandoc finished in {time.time() - t0:.2f}s.")

        # Step 4: Render Body HTML -> PDF via Headless Chrome
        print("Step 4: Rendering body HTML to PDF with Headless Chrome...")
        t0 = time.time()
        uri = f"file:///{body_html.replace(chr(92), '/')}"
        subprocess.run([
            chrome_path, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
            f'--print-to-pdf={body_pdf}', uri
        ], check=True)
        print(f"Chrome PDF render finished in {time.time() - t0:.2f}s.")

    # Step 5: Map Topic Starting Pages in Body PDF
    print("Step 5: Mapping exact starting page numbers for all 53 topics...")
    doc_body = pymupdf.open(body_pdf)
    body_total_pages = len(doc_body)
    print(f"Body PDF has {body_total_pages} pages. Caching page texts...")
    
    t0 = time.time()
    page_texts = [p.get_text() for p in doc_body]
    print(f"Extracted text from {len(page_texts)} pages in {time.time()-t0:.2f}s.")

    for item in topic_catalog:
        t_num = item['topic_num']
        target = f"Topic {t_num}."
        found_body_pno = None
        for pno in range(body_total_pages):
            if target in page_texts[pno]:
                found_body_pno = pno + 1  # 1-indexed in body
                break
        
        body_page = found_body_pno if found_body_pno else 1
        # In final master book, front matter adds exactly 2 pages (Page 1 Title, Page 2 Index)
        item['final_page'] = body_page + 2
        print(f"  Topic {t_num:2d}: {item['topic_title'][:38]:<38} -> Final Page {item['final_page']}")

    total_master_pages = body_total_pages + 2
    print(f"Final document will have {total_master_pages} pages.")

    # Step 6: Render Page 1 (Title Cover) and Page 2 (TOC Index)
    print("Step 6: Generating Front Matter (Page 1 Title & Page 2 Index)...")
    col1 = [item for item in topic_catalog if item['topic_num'] <= 27]
    col2 = [item for item in topic_catalog if item['topic_num'] > 27]

    def render_col(items):
        rows = []
        for item in items:
            t_num = item['topic_num']
            title = item['topic_title']
            pg = item['final_page']
            rows.append(f"""
            <div class="toc-item">
                <span class="toc-num">{t_num}.</span>
                <span class="toc-title" title="{title}">{title}</span>
                <span class="toc-dots"></span>
                <span class="toc-page-num">{pg}</span>
            </div>""")
        return "\n".join(rows)

    col1_html = render_col(col1)
    col2_html = render_col(col2)

    front_html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<style>
@page {{
    size: A4;
    margin: 10mm 14mm 10mm 14mm;
    @bottom-right {{
        content: counter(page);
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        font-size: 8pt;
        color: #94a3b8;
    }}
}}
* {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}}
body {{
    color: #1e293b;
    background: #ffffff;
}}

/* PAGE 1: TITLE COVER */
.cover-page {{
    height: 100vh;
    max-height: 270mm;
    page-break-after: always;
    break-after: page;
    display: flex;
    flex-direction: column;
    justify-content: center;
    box-sizing: border-box;
    padding: 8mm 0;
}}

.cover-inner {{
    border: 2px solid #e2e8f0;
    border-radius: 20px;
    padding: 26mm 18mm 20mm 18mm;
    background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.03);
    text-align: center;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100%;
}}

.cover-badge {{
    display: inline-block;
    align-self: center;
    background: #eff6ff;
    color: #2563eb;
    font-size: 9.5pt;
    font-weight: 700;
    letter-spacing: 0.08em;
    padding: 6px 18px;
    border-radius: 20px;
    border: 1px solid #bfdbfe;
    margin-bottom: 18px;
}}

.cover-heading {{
    font-size: 35pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.15;
    letter-spacing: -0.025em;
    margin: 0 0 14px 0;
}}

.accent-text {{
    color: #2563eb;
}}

.cover-lead {{
    font-size: 12.5pt;
    color: #64748b;
    line-height: 1.55;
    max-width: 86%;
    margin: 0 auto;
}}

.cover-stats-grid {{
    display: flex;
    justify-content: center;
    gap: 16px;
    margin: 30px 0;
}}

.stat-card {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 14px 18px;
    min-width: 120px;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.02);
}}

.stat-value {{
    font-size: 26pt;
    font-weight: 800;
    color: #2563eb;
    line-height: 1;
}}

.stat-title {{
    font-size: 9pt;
    font-weight: 700;
    color: #1e293b;
    margin-top: 5px;
}}

.stat-desc {{
    font-size: 7.5pt;
    color: #64748b;
    margin-top: 2px;
}}

.cover-bottom {{
    display: flex;
    justify-content: space-around;
    border-top: 1px solid #e2e8f0;
    padding-top: 16px;
    margin-top: 8px;
}}

.cover-meta-item {{
    font-size: 9pt;
    color: #475569;
}}

.cover-meta-item .meta-label {{
    font-weight: 600;
    color: #1e293b;
}}

.cover-meta-item .meta-val {{
    color: #2563eb;
    font-weight: 600;
}}

/* PAGE 2: TABLE OF CONTENTS (INDEX) */
.toc-page {{
    height: 100vh;
    max-height: 270mm;
    page-break-after: always;
    break-after: page;
    box-sizing: border-box;
    padding: 4mm 0;
}}

.toc-banner {{
    border-bottom: 2px solid #2563eb;
    padding-bottom: 5px;
    margin-bottom: 7px;
}}

.toc-title-row {{
    display: flex;
    justify-content: space-between;
    align-items: center;
}}

.toc-main-title {{
    font-size: 15pt;
    font-weight: 800;
    color: #0f172a;
    letter-spacing: -0.01em;
}}

.toc-badge {{
    background: #eff6ff;
    color: #2563eb;
    font-size: 8pt;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 12px;
    border: 1px solid #bfdbfe;
}}

.toc-subtitle {{
    font-size: 8.5pt;
    color: #64748b;
    margin: 2px 0 0 0;
}}

.toc-columns {{
    display: flex;
    gap: 14px;
    justify-content: space-between;
}}

.toc-column {{
    flex: 1;
    min-width: 0;
}}

.toc-item {{
    display: flex;
    align-items: baseline;
    font-size: 7.7pt;
    line-height: 1.32;
    padding: 1.4px 0;
    border-bottom: 1px dotted #f1f5f9;
}}

.toc-num {{
    font-weight: 700;
    color: #2563eb;
    width: 18px;
    flex-shrink: 0;
}}

.toc-title {{
    color: #1e293b;
    font-weight: 500;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    padding-right: 4px;
}}

.toc-dots {{
    flex: 1;
    border-bottom: 1px dotted #cbd5e1;
    margin: 0 4px;
    min-width: 10px;
}}

.toc-page-num {{
    font-weight: 700;
    color: #0f172a;
    flex-shrink: 0;
    font-size: 8pt;
}}
</style>
</head>
<body>

<!-- PAGE 1: TITLE COVER -->
<div class="cover-page">
    <div class="cover-inner">
        <div class="cover-top">
            <div class="cover-badge">ORACLE MYSQL 8.4 LTS &amp; 8.0 &bull; ENGINEERING REFERENCE</div>
            <h1 class="cover-heading">MySQL Architecture<br><span class="accent-text">&amp; Engineering Guide</span></h1>
            <p class="cover-lead">The definitive handbook for database design, relational modeling, advanced query optimization, concurrency control, and distributed cloud systems.</p>
        </div>

        <div class="cover-stats-grid">
            <div class="stat-card">
                <div class="stat-value">8</div>
                <div class="stat-title">Engineering Phases</div>
                <div class="stat-desc">Foundations to Production</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">53</div>
                <div class="stat-title">Curated Chapters</div>
                <div class="stat-desc">Structured Deep Dives</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">162</div>
                <div class="stat-title">Technical Modules</div>
                <div class="stat-desc">Theory &amp; SQL Code</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">{total_master_pages}</div>
                <div class="stat-title">Total Pages</div>
                <div class="stat-desc">Master Compendium</div>
            </div>
        </div>

        <div class="cover-bottom">
            <div class="cover-meta-item">
                <span class="meta-label">Target Engine:</span>
                <span class="meta-val">MySQL 8.4 LTS / InnoDB</span>
            </div>
            <div class="cover-meta-item">
                <span class="meta-label">Environment:</span>
                <span class="meta-val"><code>course_db</code> Schema</span>
            </div>
            <div class="cover-meta-item">
                <span class="meta-label">Standard:</span>
                <span class="meta-val">SQL:2016 / ACID Compliance</span>
            </div>
        </div>
    </div>
</div>

<!-- PAGE 2: TABLE OF CONTENTS (INDEX) -->
<div class="toc-page">
    <div class="toc-banner">
        <div class="toc-title-row">
            <h2 class="toc-main-title">Course Topics Index &bull; Table of Contents</h2>
            <span class="toc-badge">53 Core Topics</span>
        </div>
        <p class="toc-subtitle">Complete curriculum roadmap with exact starting page numbers across all 8 Engineering Phases</p>
    </div>

    <div class="toc-columns">
        <div class="toc-column">
            {col1_html}
        </div>
        <div class="toc-column">
            {col2_html}
        </div>
    </div>
</div>

</body>
</html>
"""
    with open(front_html, 'w', encoding='utf-8') as f:
        f.write(front_html_content)

    front_uri = f"file:///{front_html.replace(chr(92), '/')}"
    subprocess.run([
        chrome_path, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
        f'--print-to-pdf={front_pdf}', front_uri
    ], check=True)

    front_doc = pymupdf.open(front_pdf)
    print(f"Front matter rendered: {len(front_doc)} pages.")
    assert len(front_doc) == 2, f"Front matter must be exactly 2 pages, got {len(front_doc)}"

    # Step 7: Combine Front Matter (2 pages) + Body into final Master PDF
    print("Step 7: Merging Front Matter + Body into final master document...")
    final_doc = pymupdf.open()
    final_doc.insert_pdf(front_doc)
    final_doc.insert_pdf(doc_body)

    # Step 8: Build Native PDF Bookmarks / Outline Tree
    print("Step 8: Injecting hierarchical PDF bookmarks/outlines...")
    toc = [
        [1, "MySQL Architecture & Engineering Guide (Title Page)", 1],
        [1, "Course Topics Index (Table of Contents)", 2]
    ]

    current_phase = None
    for item in topic_catalog:
        p_num = item['phase_num']
        p_name = item['phase_name']
        t_num = item['topic_num']
        t_title = item['topic_title']
        p_str = f"Phase {p_num}: {p_name}"
        
        if current_phase != p_str:
            current_phase = p_str
            toc.append([1, current_phase, item['final_page']])
            
        toc.append([2, f"Topic {t_num}: {t_title}", item['final_page']])

    final_doc.set_toc(toc)

    print(f"Saving final master PDF to: {output_pdf}...")
    final_doc.save(output_pdf, garbage=4, deflate=True)
    
    final_doc.close()
    front_doc.close()
    doc_body.close()

    # Step 9: Copy to Downloads default destination
    print(f"Copying to downloads destination: {downloads_pdf}...")
    os.makedirs(os.path.dirname(downloads_pdf), exist_ok=True)
    shutil.copy2(output_pdf, downloads_pdf)

    # Cleanup temp directory
    shutil.rmtree(temp_dir, ignore_errors=True)

    final_size_mb = os.path.getsize(output_pdf) / (1024 * 1024)
    print("==========================================================")
    print(" MASTER PDF COMPILATION SUCCESSFUL!")
    print(f" Output Location:  {output_pdf}")
    print(f" Downloads Copy:   {downloads_pdf}")
    print(f" Total Pages:      {total_master_pages}")
    print(f" Total Size:       {final_size_mb:.2f} MB")
    print(f" Page 1:           Title Cover Page")
    print(f" Page 2:           53-Topic Index with Exact Page Numbers")
    print(f" Pages 3-{total_master_pages}:   Topics 1 through 53 (162 Modules)")
    print("==========================================================")

if __name__ == '__main__':
    main()
