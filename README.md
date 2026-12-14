<div align="center">
  <img src="icon.png" alt="ClearSight Docs Logo" width="110" />
  <h1>📄 ClearSight Docs</h1>
  <p><strong>Privacy-first PDF manipulation and Optical Character Recognition (OCR) utility — run 100% offline on desktop or self-host via Docker.</strong></p>

  <p>
    <img src="https://img.shields.io/badge/version-1.0.0-00C853.svg?style=flat-square" alt="version" />
    <img src="https://img.shields.io/badge/Electron-42-47848F.svg?style=flat-square&logo=electron" alt="Electron" />
    <img src="https://img.shields.io/badge/React-19-61DAFB.svg?style=flat-square&logo=react" alt="React" />
    <img src="https://img.shields.io/badge/FastAPI-Python%203.10%2B-009688.svg?style=flat-square&logo=fastapi" alt="FastAPI" />
    <img src="https://img.shields.io/badge/Docker-Self--Hosted-2496ED.svg?style=flat-square&logo=docker" alt="Docker" />
    <img src="https://img.shields.io/badge/Platforms-Windows%20%7C%20macOS%20%7C%20Linux-222222.svg?style=flat-square" alt="Platforms" />
  </p>

  <p>
    <a href="#features">Features</a> •
    <a href="#download--first-launch">Download</a> •
    <a href="#getting-started">Getting Started</a> •
    <a href="#architecture">Architecture</a> •
    <a href="#release-notes">Release Notes</a>
  </p>
</div>

---

**ClearSight Docs** combines PDF merging, splitting, page deletion, compression, format conversion, and Tesseract-powered OCR in a single privacy-first toolkit built with **React**, **FastAPI**, and **Electron**. All processing happens locally on your machine or your own Docker host—your documents never touch third-party cloud servers.

- **Desktop Releases (v1.0.0)**: [GitHub Releases](https://github.com/vtajaros/clearsight-docs-offline-document-utility/releases/tag/v1.0.0) (`.exe`, `.dmg`, `.AppImage`)
- **Web UI (GitHub Pages)**: [clearsight-docs-offline-document-utility](https://vtajaros.github.io/clearsight-docs-offline-document-utility/) *(requires a running Docker/FastAPI backend via `VITE_API_BASE_URL`)*

| Pillar | What It Does |
|---|---|
| **Merge & Page Tools** | Combine PDFs with drag-and-drop reordering, split by page range, or delete pages via interactive thumbnails. |
| **PDF Compression** | Shrink file sizes with Low, Medium, and High optimization presets using image recompression and stream tuning. |
| **Tesseract OCR Engine** | Turn scanned PDFs into Plain Text (`.txt`) or Unicode-safe Searchable PDFs with live WebSocket progress. |
| **Format Conversion** | Export PDF pages to PNG/JPEG ZIP archives or assemble multiple images into a custom-sized PDF. |
| **Desktop & Web Modes** | Zero-overhead local path bypass in Electron desktop builds, or standard multipart + Docker self-hosting on the web. |

---

## Features

### 📑 Merge, Split & Page Management

- **Merge PDFs**: Combine multiple PDF documents sequentially with drag-and-drop reordering (`@dnd-kit`) and quick sorting by filename or date.
- **Split PDF**: Extract specific page ranges or burst a document into individual single-page PDF files.
- **Delete Pages**: Selectively remove unwanted pages using an interactive `pdfjs-dist` thumbnail grid and page previews.

### 🗜️ PDF Compression

- **Three Optimization Presets**: Choose between **Low**, **Medium**, and **High** compression levels to balance visual fidelity against file size.
- **Stream & Image Optimization**: Recompresses embedded images and optimizes PDF object streams locally via PyMuPDF / `pypdf`.

### 🔍 Optical Character Recognition (OCR)

- **Searchable PDF & Plain Text**: Convert scanned documents into `.txt` files or Tesseract's native Unicode-safe Searchable PDFs.
- **Multi-Language Support**: Supports English (`eng`), Filipino (`fil`), Japanese (`jpn`), and Simplified Chinese (`chi_sim`).
- **Quality Presets & Force OCR**: Choose **Fast**, **Balanced**, or **Accurate** (grayscale/CLAHE preprocessing + LSTM `--oem 1`), toggle **Force OCR** on mixed scanned PDFs, and track progress in real time over WebSockets.

### 🖼️ Format Conversion (PDF ↔ Images)

- **PDF to Images**: Render pages into high-quality **PNG** or **JPEG** images bundled in a downloadable `.zip` archive.
- **Image to PDF**: Combine multiple images into a single unified PDF with customizable page sizes, margins, and orientations.

### 🖥️ Offline Desktop & Self-Hosted Web Modes

- **100% Offline Desktop App**: Cross-platform Electron installers bundle the Python FastAPI backend via PyInstaller—no cloud account or internet connection required.
- **Docker Self-Hosting**: Deploy the full stack (React UI + FastAPI backend + Poppler + Tesseract) with a single `docker compose up --build`.

---

## Download & First Launch

- **Standalone Installers**: Download the installer for **Windows** (`.exe`), **macOS** (`.dmg`), or **Linux** (`.AppImage`) from [GitHub Releases (v1.0.0)](https://github.com/vtajaros/clearsight-docs-offline-document-utility/releases/tag/v1.0.0).
- **Platform Notes**: On Linux, make the `AppImage` executable before launching (`chmod +x ClearSight*.AppImage && ./ClearSight*.AppImage`). Windows and macOS installers are currently unsigned, so SmartScreen or Gatekeeper may prompt on first launch.
- **Offline OCR Requirement**: For offline OCR and PDF-to-Image conversion in the desktop app, ensure **Poppler** and **Tesseract OCR** are installed on your system (see [System Prerequisites](#system-prerequisites-local--offline) below).

---

## Getting Started

### Running with Docker (Web Mode)

The fastest way to run ClearSight Docs with all native dependencies pre-installed:

```bash
docker compose up --build
```

Then open `http://localhost:8000` in your browser.

### System Prerequisites (Local / Offline)

To run the backend locally or use offline OCR in the desktop app, install **Poppler Utilities** (`pdftoppm`) and **Tesseract OCR** (`tesseract`):

<details>
<summary><b>📦 Install Poppler &amp; Tesseract (Ubuntu/Debian, Fedora, Arch, macOS, Windows)</b></summary>

**Debian / Ubuntu:**
```bash
sudo apt update && sudo apt install -y poppler-utils tesseract-ocr
```

**Fedora / RHEL:**
```bash
sudo dnf install -y poppler-utils tesseract
```

**Arch / Manjaro:**
```bash
sudo pacman -S poppler tesseract
```

**macOS (Homebrew):**
```bash
brew install poppler tesseract
```

**Windows:**
- **Poppler**: Download Poppler for Windows and set `POPPLER_PATH` to its `/bin` directory.
- **Tesseract**: Install Tesseract OCR, add it to your system `PATH`, and optionally set `TESSDATA_PREFIX` for additional language packs (`fil`, `jpn`, `chi_sim`).

</details>

### Local Development Setup

```bash
# 1. Clone the repository
git clone https://github.com/vtajaros/clearsight-docs-offline-document-utility.git
cd clearsight-docs-offline-document-utility

# 2. Set up the Python FastAPI backend
cd backend
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 3. Install frontend & Electron dependencies
cd ../frontend
npm install --legacy-peer-deps
npm run dev
```

### Developer Commands

| Command | Directory | Purpose |
|---|---|---|
| `npm run dev` | `frontend/` | Start Vite dev server with Electron HMR |
| `npm run build` | `frontend/` | Type-check (`tsc -b`) and build production bundle |
| `npm run test` | `frontend/` | Run Vitest frontend test suite |
| `npm run lint` | `frontend/` | Run ESLint across the frontend codebase |
| `npm run dist:linux` | `frontend/` | Package Linux `.AppImage` installer |
| `npm run dist:win` | `frontend/` | Package Windows NSIS `.exe` installer |
| `npm run dist:mac` | `frontend/` | Package macOS `.dmg` installer |
| `pytest` | `backend/` | Run backend FastAPI & path-bypass tests |

### Web & GitHub Pages Deployment

ClearSight Docs can also run as a web app by pairing the static frontend on GitHub Pages with the containerized FastAPI backend (via `render.yaml` / `Dockerfile`):

1. **Deploy the backend** using the included [`render.yaml`](render.yaml) Blueprint on Render (or any Docker host supporting WebSockets and `PORT` env injection).
2. **Connect GitHub Pages**: Set the repository Actions variable `VITE_API_BASE_URL` to your deployed backend URL (e.g. `https://clearsight-docs-api.onrender.com`, no trailing slash) and run the **Deploy Frontend to GitHub Pages** workflow.
3. **Exporting files in the browser**: Chromium-based browsers open a native **Save As** dialog via the File System Access API (`showSaveFilePicker`); Firefox falls back to standard browser downloads (enable *"Always ask you where to save files"* in Firefox settings to pick a folder each time).

---

## Architecture

ClearSight Docs pairs a sandboxed **React 19 + Tailwind CSS v4** frontend (hosted in Electron or served statically) with a local **FastAPI** document processing engine.

```mermaid
flowchart LR
    subgraph Client [Frontend — React 19 + Vite]
        UI[Workspace UI & pdfjs-dist]
    end
    subgraph Shell [Desktop Shell — Optional]
        IPC[Electron IPC / contextBridge]
    end
    subgraph Backend [FastAPI Local Server]
        API[REST & WebSocket Endpoints] --> Services[PDF & OCR Services]
    end
    subgraph Native [Native Binaries & Libraries]
        Tools[Tesseract OCR / Poppler / PyMuPDF / pypdf]
    end
    UI <--> IPC
    UI <-->|HTTP / WebSockets| API
    Services --> Tools
```

### Desktop vs. Web Mode (Dual-Ingest Strategy)

- **Desktop (Electron)**: Uses Electron IPC (`dialog:openFiles`) and a **local path bypass** (`file_path` / `files_path`) with strict path sanitization (`Path.resolve(strict=True)`), eliminating HTTP multipart serialization overhead on large multi-gigabyte PDFs.
- **Web (Docker)**: Disables local path bypass (`CLEARSIGHT_ALLOW_LOCAL_PATHS=false`), serves the built React app from FastAPI (`CLEARSIGHT_STATIC_DIR`), and uses standard multipart file uploads with `ws://` / `wss://` progress sockets.

### Project Structure

```text
clearsight/
├── backend/
│   ├── api.py              # FastAPI app, Dual-Ingest dependencies & CleanupFileResponse
│   ├── run_backend.py      # PyInstaller / local server entrypoint
│   ├── routers/            # Modular REST & WebSocket route handlers
│   ├── services/           # PDF merge, split, compress, convert & Tesseract OCR services
│   ├── utils/              # Poppler resolution & filesystem helpers
│   └── tests/              # Pytest API & path-bypass test suites
├── frontend/
│   ├── src/
│   │   ├── components/     # Tool panels, thumbnail grids & custom titlebar
│   │   ├── hooks/          # Backend API, WebSocket progress & Electron IPC hooks
│   │   └── types.ts        # Shared TypeScript interfaces
│   └── public/             # Static icons & web assets
├── Dockerfile              # Multi-stage Docker build (Frontend + FastAPI + Poppler/Tesseract)
├── docker-compose.yml      # Single-command self-hosted web deployment
└── ARCHITECTURE.md         # Canonical architectural boundaries & developer rules
```

### Key Tech Stack

- **Frontend**: React 19, TypeScript, Vite, Tailwind CSS v4, `pdfjs-dist`, `@dnd-kit`, Electron 42
- **Backend**: Python 3.10+, FastAPI, Uvicorn
- **Processing**: `pypdf`, `pymupdf`, `pytesseract`, `pdf2image`, `img2pdf`, `Pillow`, `opencv-python`, `numpy`

---

## Release Notes

<details open>
<summary><b>🚀 v1.0.0 — Initial Desktop &amp; Docker Release</b></summary>

- **Offline Desktop Installers**: Cross-platform builds for Windows (`.exe`), macOS (`.dmg`), and Linux (`.AppImage`) bundling the Python FastAPI backend with PyInstaller.
- **OCR Accuracy & Reliability Fixes**:
  - Fixed inverted deskewing in Accurate mode and replaced harsh thresholding with grayscale/CLAHE preprocessing for Tesseract LSTM (`--oem 1`).
  - Switched searchable PDF generation to Tesseract's native Unicode-safe PDF output.
  - Added **Force OCR** toggle in the UI and improved embedded-text detection so mixed scanned PDFs aren't skipped.
- **Web & Docker Support**: Added multi-stage `Dockerfile`, `docker-compose.yml`, and GitHub Pages deployment workflow for static frontend hosting.
- **Streamlined Toolkit**: Removed experimental Bookmarks and Bionic Reading panels to focus on core PDF and OCR workflows.

</details>

---

<div align="center">
  <i>Built for fast, private, offline-first document workflows.</i>
</div>
