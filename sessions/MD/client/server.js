const express = require("express");
const multer = require("multer");
const path = require("path");
const fs = require("fs");
const os = require("os");
const { spawn } = require("child_process");
const { ZipArchive } = require("archiver");

const app = express();
const PORT = 3000;

// Enable CORS so requests from VS Code Live Server (port 5500) are permitted
app.use((req, res, next) => {
    res.header("Access-Control-Allow-Origin", "*");
    res.header("Access-Control-Allow-Methods", "GET, POST, OPTIONS");
    res.header("Access-Control-Allow-Headers", "Content-Type");
    res.header("Access-Control-Expose-Headers", "X-Destination-Folder");
    if (req.method === "OPTIONS") {
        return res.sendStatus(200);
    }
    next();
});

app.use(express.json());

const upload = multer({
    storage: multer.memoryStorage(),
    limits: { fileSize: 50 * 1024 * 1024 } // 50MB total upload limit
});

// Serve static files (prefer built Vite client if available)
const clientDist = path.join(__dirname, "client", "dist");
if (fs.existsSync(clientDist)) {
    app.use(express.static(clientDist));
}
app.use(express.static(__dirname));
app.use(express.static(path.join(__dirname, "public")));

// Resolve Pandoc executable path
function getPandocPath() {
    const localPandoc = path.join(os.homedir(), "AppData", "Local", "Pandoc", "pandoc.exe");
    if (fs.existsSync(localPandoc)) return localPandoc;
    const pfPandoc = "C:\\Program Files\\Pandoc\\pandoc.exe";
    if (fs.existsSync(pfPandoc)) return pfPandoc;
    return "pandoc";
}

// Resolve headless browser (Chrome or Edge) for PDF rendering
function getBrowserPath() {
    const chrome = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe";
    if (fs.existsSync(chrome)) return chrome;
    const edge = "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe";
    if (fs.existsSync(edge)) return edge;
    const edge64 = "C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe";
    if (fs.existsSync(edge64)) return edge64;
    return null;
}

// Resolve default destination folder: Downloads/pandoc_md_to_pdf
function getDestinationFolder(customFolder) {
    if (customFolder && typeof customFolder === "string" && customFolder.trim()) {
        const trimmed = customFolder.trim();
        if (path.isAbsolute(trimmed)) {
            return trimmed;
        }
        return path.join(os.homedir(), trimmed);
    }
    return path.join(os.homedir(), "Downloads", "pandoc_md_to_pdf");
}

// Helper: Convert one or more markdown files to a single DOCX
function convertToDocx(inputPaths, outputPath, pandocPath) {
    return new Promise((resolve, reject) => {
        const pandoc = spawn(pandocPath, [...inputPaths, "-o", outputPath]);
        let errorOutput = "";

        pandoc.stderr.on("data", data => {
            errorOutput += data.toString();
        });

        pandoc.on("error", reject);

        pandoc.on("close", code => {
            if (code !== 0) {
                reject(new Error(errorOutput || "Pandoc DOCX conversion failed."));
            } else {
                resolve(outputPath);
            }
        });
    });
}

// Helper: Convert one or more markdown files to a single PDF
function convertToPdf(inputPaths, outputPath, cssPath, pandocPath, browserPath) {
    return new Promise((resolve, reject) => {
        const tempDir = path.dirname(outputPath);
        const uniqueId = `${Date.now()}_${Math.random().toString(36).substring(7)}`;
        const htmlPath = path.join(tempDir, `intermediate_${uniqueId}.html`);

        const pandoc = spawn(pandocPath, [
            ...inputPaths,
            "-s",
            "-c",
            cssPath,
            "-o",
            htmlPath
        ]);

        let errorOutput = "";

        pandoc.stderr.on("data", data => {
            errorOutput += data.toString();
        });

        pandoc.on("error", err => {
            if (fs.existsSync(htmlPath)) fs.unlinkSync(htmlPath);
            reject(err);
        });

        pandoc.on("close", code => {
            if (code !== 0) {
                if (fs.existsSync(htmlPath)) fs.unlinkSync(htmlPath);
                return reject(new Error(errorOutput || "Pandoc HTML generation failed."));
            }

            const renderer = spawn(browserPath, [
                "--headless",
                "--disable-gpu",
                "--no-pdf-header-footer",
                "--run-all-compositor-stages-before-draw",
                `--print-to-pdf=${outputPath}`,
                htmlPath
            ]);

            renderer.on("error", rErr => {
                if (fs.existsSync(htmlPath)) fs.unlinkSync(htmlPath);
                reject(rErr);
            });

            renderer.on("close", rCode => {
                if (fs.existsSync(htmlPath)) fs.unlinkSync(htmlPath);
                if (rCode !== 0 || !fs.existsSync(outputPath)) {
                    reject(new Error("PDF rendering failed in browser engine."));
                } else {
                    resolve(outputPath);
                }
            });
        });
    });
}

// Generate unique filename for archive avoiding collision
function deduplicateFilename(baseName, existingSet) {
    let name = baseName;
    const ext = path.extname(baseName);
    const stem = path.basename(baseName, ext);
    let counter = 1;
    while (existingSet.has(name.toLowerCase())) {
        name = `${stem} (${counter})${ext}`;
        counter++;
    }
    existingSet.add(name.toLowerCase());
    return name;
}


// Endpoint: Fetch default destination folder info
app.get("/destination-info", (req, res) => {
    const defaultFolder = getDestinationFolder();
    res.json({ defaultFolder });
});

// POST /convert: Handles single or multiple file uploads and saves to destination folder
app.post("/convert", upload.array("markdown", 50), async (req, res) => {
    const files = req.files && req.files.length ? req.files : (req.file ? [req.file] : []);

    if (!files.length) {
        return res.status(400).send("Please select at least one Markdown file.");
    }

    for (const f of files) {
        if (!f.originalname.toLowerCase().endsWith(".md")) {
            return res.status(400).send(`Invalid file "${f.originalname}". Only .md files are supported.`);
        }
    }

    const format = (req.body.format || "pdf").toLowerCase();
    const isPdf = format === "pdf";
    const ext = isPdf ? ".pdf" : ".docx";
    const mode = (req.body.mode || (files.length > 1 ? "separate" : "single")).toLowerCase();

    // Prepare destination folder
    const destFolder = getDestinationFolder(req.body.destinationFolder);
    fs.mkdirSync(destFolder, { recursive: true });
    res.setHeader("X-Destination-Folder", destFolder);

    const pandocPath = getPandocPath();
    const browserPath = isPdf ? getBrowserPath() : null;

    if (isPdf && !browserPath) {
        return res.status(500).send("No headless browser (Chrome or Edge) found for PDF export.");
    }

    const tempDir = fs.mkdtempSync(path.join(os.tmpdir(), "md-convert-"));

    // Prepare CSS for PDF
    let cssPath = null;
    if (isPdf) {
        cssPath = path.join(tempDir, "print.css");
        const requestedTemplate = (req.body.template || "modern").toLowerCase();
        const templateFileName = requestedTemplate === "editorial" ? "editorial.css" : "modern.css";
        const templateFilePath = path.join(__dirname, "templates", templateFileName);

        let printCss = "";
        if (fs.existsSync(templateFilePath)) {
            printCss = fs.readFileSync(templateFilePath, "utf-8");
        } else {
            printCss = `
                @page {
                    size: A4;
                    margin: 12mm 16mm 12mm 16mm;
                    @bottom-right {
                        content: counter(page);
                        font-family: sans-serif;
                        font-size: 8.5pt;
                        color: #94a3b8;
                    }
                }
                header, #title-block-header { display: none !important; margin: 0 !important; padding: 0 !important; height: 0 !important; }
                body > *:first-child, body > header + *, body > #title-block-header + *, h1:first-of-type { margin-top: 0 !important; padding-top: 0 !important; }
                body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; line-height: 1.6; margin: 0; }
                h1 { color: #2563eb; border-bottom: 2px solid #e2e8f0; }
                table { border-collapse: collapse; width: 100%; }
                th, td { border: 1px solid #d0d7de; padding: 8px 12px; }
                ul, ol { padding-left: 48px; }
            `;
        }

        // Dynamic Element Styling Overrides (Table Styles, Code Themes, Accent Colors)
        const tableStyle = (req.body.tableStyle || "modern_striped").toLowerCase();
        const codeTheme = (req.body.codeTheme || "one_dark").toLowerCase();
        const accentColor = (req.body.accentColor || "blue").toLowerCase();

        const colorMap = {
            blue: "#2563eb",
            indigo: "#4f46e5",
            emerald: "#059669",
            purple: "#9333ea",
            slate: "#334155"
        };
        const activeAccent = colorMap[accentColor] || "#2563eb";

        let customElementCss = `\n/* Dynamic Accent Color */\nh1, h2 { color: ${activeAccent} !important; }\n`;

        // 1. Table Style Overrides
        if (tableStyle === "minimal_clean") {
            customElementCss += `
                /* Minimalist Clean Table */
                table { border-collapse: collapse !important; width: 100% !important; margin: 16px 0 !important; border-top: 2px solid #334155 !important; border-bottom: 2px solid #334155 !important; border-left: none !important; border-right: none !important; }
                th { border: none !important; border-bottom: 1.5px solid #64748b !important; padding: 10px 12px !important; font-weight: 700 !important; text-align: left !important; background: transparent !important; color: #0f172a !important; }
                td { border: none !important; border-bottom: 1px solid #f1f5f9 !important; padding: 9px 12px !important; color: #334155 !important; }
                tr:last-child td { border-bottom: none !important; }
            `;
        } else if (tableStyle === "executive_navy") {
            customElementCss += `
                /* Executive Dark Navy Table */
                table { border-collapse: separate !important; border-spacing: 0 !important; width: 100% !important; margin: 16px 0 !important; border: 1px solid #cbd5e1 !important; border-radius: 6px !important; overflow: hidden !important; }
                th { background: #0f172a !important; color: #ffffff !important; padding: 10px 14px !important; font-weight: 600 !important; text-align: left !important; border: none !important; border-bottom: 2px solid #334155 !important; }
                td { padding: 9px 14px !important; border: none !important; border-bottom: 1px solid #e2e8f0 !important; color: #334155 !important; }
                tbody tr:nth-child(even) { background-color: #f8fafc !important; }
                tbody tr:last-child td { border-bottom: none !important; }
            `;
        } else if (tableStyle === "academic_bordered") {
            customElementCss += `
                /* Academic Boxed Table */
                table { border-collapse: collapse !important; width: 100% !important; margin: 16px 0 !important; border: 1px solid #94a3b8 !important; }
                th { background: #f1f5f9 !important; color: #0f172a !important; font-weight: 700 !important; border: 1px solid #94a3b8 !important; padding: 8px 12px !important; text-align: left !important; }
                td { border: 1px solid #94a3b8 !important; padding: 7px 12px !important; color: #1e293b !important; }
            `;
        } else {
            // Default: modern_striped
            customElementCss += `
                /* Modern Striped Table */
                table { border-collapse: separate !important; border-spacing: 0 !important; width: 100% !important; margin: 16px 0 !important; border: 1.5px solid #e2e8f0 !important; border-radius: 8px !important; overflow: hidden !important; }
                th { background: #f0f7ff !important; color: #1e40af !important; padding: 10px 14px !important; font-weight: 700 !important; text-align: left !important; border-bottom: 1.5px solid #bfdbfe !important; }
                td { padding: 9px 14px !important; border-bottom: 1px solid #f1f5f9 !important; color: #334155 !important; }
                tbody tr:nth-child(even) { background-color: #f8fafc !important; }
                tbody tr:last-child td { border-bottom: none !important; }
            `;
        }

        // 2. Comprehensive Code Theme Overrides with Print Color Preservation
        if (codeTheme === "github_light") {
            customElementCss += `
                /* GitHub Light Theme */
                div.sourceCode,
                pre.sourceCode,
                pre:has(code),
                pre {
                    background-color: #f6f8fa !important;
                    border: 1px solid #d0d7de !important;
                    border-left: 4px solid #2da44e !important;
                    border-radius: 8px !important;
                    padding: 14px 18px !important;
                    color: #24292f !important;
                    margin: 1.2em 0 !important;
                    -webkit-print-color-adjust: exact !important;
                    print-color-adjust: exact !important;
                }
                div.sourceCode pre,
                div.sourceCode pre.sourceCode,
                pre code,
                pre > code.sourceCode {
                    background-color: transparent !important;
                    color: #24292f !important;
                    font-family: 'Fira Code', 'JetBrains Mono', Consolas, "Courier New", monospace !important;
                    font-size: 9.5pt !important;
                    line-height: 1.6 !important;
                    border: none !important;
                    padding: 0 !important;
                    -webkit-print-color-adjust: exact !important;
                    print-color-adjust: exact !important;
                }
                @media print {
                    div.sourceCode,
                    div.sourceCode pre,
                    pre.sourceCode,
                    pre {
                        background-color: #f6f8fa !important;
                        color: #24292f !important;
                        border: 1px solid #d0d7de !important;
                        border-left: 4px solid #2da44e !important;
                        -webkit-print-color-adjust: exact !important;
                        print-color-adjust: exact !important;
                    }
                }
                div.sourceCode code span.kw, div.sourceCode code span.cf, div.sourceCode code span.im, code span.kw, code span.cf, code span.im { color: #cf222e !important; font-weight: 600 !important; }
                div.sourceCode code span.fu, div.sourceCode code span.bu, code span.fu, code span.bu { color: #8250df !important; font-weight: 500 !important; }
                div.sourceCode code span.st, div.sourceCode code span.ch, div.sourceCode code span.ss, div.sourceCode code span.vs, code span.st, code span.ch { color: #0a3069 !important; }
                div.sourceCode code span.dv, div.sourceCode code span.fl, div.sourceCode code span.bn, code span.dv, code span.fl { color: #0550ae !important; font-weight: 500 !important; }
                div.sourceCode code span.co, div.sourceCode code span.cv, div.sourceCode code span.do, code span.co { color: #6e7781 !important; font-style: italic !important; }
                div.sourceCode code span.va, code span.va { color: #953800 !important; }
                div.sourceCode code span.dt, div.sourceCode code span.at, code span.dt { color: #cf222e !important; }
                div.sourceCode code span.op, code span.op { color: #24292e !important; }
            `;
        } else if (codeTheme === "dracula") {
            customElementCss += `
                /* Dracula Night Theme */
                div.sourceCode,
                pre.sourceCode,
                pre:has(code),
                pre {
                    background-color: #282a36 !important;
                    border: 1px solid #44475a !important;
                    border-left: 4px solid #bd93f9 !important;
                    border-radius: 8px !important;
                    padding: 14px 18px !important;
                    color: #f8f8f2 !important;
                    margin: 1.2em 0 !important;
                    -webkit-print-color-adjust: exact !important;
                    print-color-adjust: exact !important;
                }
                div.sourceCode pre,
                div.sourceCode pre.sourceCode,
                pre code,
                pre > code.sourceCode {
                    background-color: transparent !important;
                    color: #f8f8f2 !important;
                    font-family: 'Fira Code', 'JetBrains Mono', Consolas, "Courier New", monospace !important;
                    font-size: 9.5pt !important;
                    line-height: 1.6 !important;
                    border: none !important;
                    padding: 0 !important;
                    -webkit-print-color-adjust: exact !important;
                    print-color-adjust: exact !important;
                }
                @media print {
                    div.sourceCode,
                    div.sourceCode pre,
                    pre.sourceCode,
                    pre {
                        background-color: #282a36 !important;
                        color: #f8f8f2 !important;
                        border: 1px solid #44475a !important;
                        border-left: 4px solid #bd93f9 !important;
                        -webkit-print-color-adjust: exact !important;
                        print-color-adjust: exact !important;
                    }
                }
                div.sourceCode code span.kw, div.sourceCode code span.cf, div.sourceCode code span.im, code span.kw, code span.cf, code span.im { color: #ff79c6 !important; font-weight: 600 !important; }
                div.sourceCode code span.fu, div.sourceCode code span.bu, code span.fu, code span.bu { color: #50fa7b !important; font-weight: 500 !important; }
                div.sourceCode code span.st, div.sourceCode code span.ch, div.sourceCode code span.ss, div.sourceCode code span.vs, code span.st, code span.ch { color: #f1fa8c !important; }
                div.sourceCode code span.dv, div.sourceCode code span.fl, div.sourceCode code span.bn, code span.dv, code span.fl { color: #bd93f9 !important; font-weight: 500 !important; }
                div.sourceCode code span.co, div.sourceCode code span.cv, div.sourceCode code span.do, code span.co { color: #6272a4 !important; font-style: italic !important; }
                div.sourceCode code span.va, code span.va { color: #8be9fd !important; }
                div.sourceCode code span.dt, div.sourceCode code span.at, code span.dt { color: #8be9fd !important; }
                div.sourceCode code span.op, code span.op { color: #ff79c6 !important; }
            `;
        } else {
            // Default: one_dark (One Dark Pro)
            customElementCss += `
                /* One Dark Pro Theme */
                div.sourceCode,
                pre.sourceCode,
                pre:has(code),
                pre {
                    background-color: #282c34 !important;
                    border: 1px solid #3e4451 !important;
                    border-left: 4px solid #61afef !important;
                    border-radius: 8px !important;
                    padding: 14px 18px !important;
                    color: #abb2bf !important;
                    margin: 1.2em 0 !important;
                    -webkit-print-color-adjust: exact !important;
                    print-color-adjust: exact !important;
                }
                div.sourceCode pre,
                div.sourceCode pre.sourceCode,
                pre code,
                pre > code.sourceCode {
                    background-color: transparent !important;
                    color: #abb2bf !important;
                    font-family: 'Fira Code', 'JetBrains Mono', Consolas, "Courier New", monospace !important;
                    font-size: 9.5pt !important;
                    line-height: 1.6 !important;
                    border: none !important;
                    padding: 0 !important;
                    -webkit-print-color-adjust: exact !important;
                    print-color-adjust: exact !important;
                }
                @media print {
                    div.sourceCode,
                    div.sourceCode pre,
                    pre.sourceCode,
                    pre {
                        background-color: #282c34 !important;
                        color: #abb2bf !important;
                        border: 1px solid #3e4451 !important;
                        border-left: 4px solid #61afef !important;
                        -webkit-print-color-adjust: exact !important;
                        print-color-adjust: exact !important;
                    }
                }
                div.sourceCode code span.kw, div.sourceCode code span.cf, div.sourceCode code span.im, code span.kw, code span.cf, code span.im { color: #c678dd !important; font-weight: 600 !important; }
                div.sourceCode code span.fu, div.sourceCode code span.bu, code span.fu, code span.bu { color: #61afef !important; font-weight: 500 !important; }
                div.sourceCode code span.st, div.sourceCode code span.ch, div.sourceCode code span.ss, div.sourceCode code span.vs, code span.st, code span.ch { color: #98c379 !important; }
                div.sourceCode code span.dv, div.sourceCode code span.fl, div.sourceCode code span.bn, code span.dv, code span.fl { color: #d19a66 !important; font-weight: 500 !important; }
                div.sourceCode code span.co, div.sourceCode code span.cv, div.sourceCode code span.do, code span.co { color: #7f848e !important; font-style: italic !important; }
                div.sourceCode code span.va, code span.va { color: #e06c75 !important; }
                div.sourceCode code span.dt, div.sourceCode code span.at, code span.dt { color: #e5c07b !important; }
                div.sourceCode code span.op, code span.op { color: #56b6c2 !important; }
            `;
        }

        printCss += customElementCss;
        fs.writeFileSync(cssPath, printCss);
    }

    try {
        // CASE 1: Single file conversion
        if (files.length === 1 && mode !== "merge") {
            const file = files[0];
            const inputPath = path.join(tempDir, "input.md");
            fs.writeFileSync(inputPath, file.buffer);

            const originalName = path.basename(file.originalname);
            const outputName = originalName.replace(/\.md$/i, ext);
            const outputPath = path.join(tempDir, `output${ext}`);

            if (isPdf) {
                await convertToPdf([inputPath], outputPath, cssPath, pandocPath, browserPath);
            } else {
                await convertToDocx([inputPath], outputPath, pandocPath);
            }

            // Copy to default destination folder on disk
            const savedPath = path.join(destFolder, outputName);
            fs.copyFileSync(outputPath, savedPath);

            res.download(outputPath, outputName, () => {
                fs.rmSync(tempDir, { recursive: true, force: true });
            });
            return;
        }

        // CASE 2: Multiple files MERGED into a single output document
        if (mode === "merge") {
            const inputPaths = [];
            for (let i = 0; i < files.length; i++) {
                const inputPath = path.join(tempDir, `input_${i}.md`);
                fs.writeFileSync(inputPath, files[i].buffer);
                inputPaths.push(inputPath);
            }

            const outputName = `combined_document${ext}`;
            const outputPath = path.join(tempDir, `output${ext}`);

            if (isPdf) {
                await convertToPdf(inputPaths, outputPath, cssPath, pandocPath, browserPath);
            } else {
                await convertToDocx(inputPaths, outputPath, pandocPath);
            }

            // Copy to default destination folder on disk
            const savedPath = path.join(destFolder, outputName);
            fs.copyFileSync(outputPath, savedPath);

            res.download(outputPath, outputName, () => {
                fs.rmSync(tempDir, { recursive: true, force: true });
            });
            return;
        }

        // CASE 3: Multiple files converted separately and bundled into a ZIP
        const zipFilename = `converted_documents_${format}.zip`;
        res.attachment(zipFilename);

        const archive = new ZipArchive({ zlib: { level: 9 } });

        archive.on("error", err => {
            fs.rmSync(tempDir, { recursive: true, force: true });
            if (!res.headersSent) {
                res.status(500).send("Archiving failed: " + err.message);
            }
        });

        res.on("finish", () => {
            fs.rmSync(tempDir, { recursive: true, force: true });
        });

        archive.pipe(res);

        const existingNames = new Set();

        for (let i = 0; i < files.length; i++) {
            const file = files[i];
            const inputPath = path.join(tempDir, `input_${i}.md`);
            fs.writeFileSync(inputPath, file.buffer);

            const outPath = path.join(tempDir, `output_${i}${ext}`);

            if (isPdf) {
                await convertToPdf([inputPath], outPath, cssPath, pandocPath, browserPath);
            } else {
                await convertToDocx([inputPath], outPath, pandocPath);
            }

            const originalBase = path.basename(file.originalname).replace(/\.md$/i, ext);
            const finalArchiveName = deduplicateFilename(originalBase, existingNames);

            // Copy individual converted file directly into destination folder on disk!
            const savedFilePath = path.join(destFolder, finalArchiveName);
            fs.copyFileSync(outPath, savedFilePath);

            // Also add to the ZIP stream for client download
            archive.file(outPath, { name: finalArchiveName });
        }

        await archive.finalize();

    } catch (err) {
        fs.rmSync(tempDir, { recursive: true, force: true });
        if (!res.headersSent) {
            res.status(500).send("Conversion error: " + err.message);
        }
    }
});

app.listen(PORT, () => {
    console.log(`Server running at http://localhost:${PORT}`);
});
