# ClearSight Docs

ClearSight Docs is a privacy-first PDF manipulation and Optical Character Recognition (OCR) utility built with **React**, **FastAPI**, and **Electron**. Run it as a **100% offline desktop application** (`.exe`, `.dmg`, `.AppImage`) or **self-host it on the web** via Docker.

- **Web UI (GitHub Pages)**: https://vtajaros.github.io/clearsight-docs-offline-document-utility/ *(requires a running Docker/FastAPI backend via `VITE_API_BASE_URL`)*
- **Desktop Releases (v1.0.0)**: https://github.com/vtajaros/clearsight-docs-offline-document-utility/releases/tag/v1.0.0

## Core Features

- **Merge PDFs**: Combine multiple PDF documents sequentially with drag-and-drop reordering and sorting (by name or date).
- **Split PDF**: Extract specific page ranges or split a document into individual single-page files.
- **Delete Pages**: Selectively remove pages using an interactive thumbnail grid and page previews.
- **Compress PDF**: Reduce file sizes with Low, Medium, and High optimization presets using image recompression and stream optimization.
- **OCR PDF**: Convert scanned documents into Plain Text (`.txt`) or Unicode-safe Searchable PDFs using Tesseract OCR (`eng`, `fil`, `jpn`, `chi_sim`), with Fast / Balanced / Accurate modes, **Force OCR**, and live WebSocket progress.
- **Format Conversion**:
  - **PDF to Images**: Export pages into high-quality PNG or JPEG ZIP archives.
  - **Image to PDF**: Combine multiple images into a unified PDF with customizable page sizes, margins, and orientations.

## Release Notes — v1.0.0

- **Offline Desktop Installers**: Cross-platform builds for Windows (`.exe`), macOS (`.dmg`), and Linux (`.AppImage`) bundling the Python FastAPI backend with PyInstaller.
- **OCR Accuracy & Reliability Fixes**:
  - Fixed inverted deskewing in Accurate mode and replaced harsh thresholding with grayscale/CLAHE preprocessing for Tesseract LSTM (`--oem 1`).
  - Switched searchable PDF generation to Tesseract's native Unicode-safe PDF output.
  - Added **Force OCR** toggle in the UI and improved embedded-text detection so mixed scanned PDFs aren't skipped.
- **Web & Docker Support**: Added multi-stage `Dockerfile`, `docker-compose.yml`, and GitHub Pages deployment workflow for static frontend hosting.
- **Streamlined Toolkit**: Removed experimental Bookmarks and Bionic Reading panels to focus on core PDF and OCR workflows.

## Architecture & Tech Stack

- **Frontend**: React 19, Vite, Tailwind CSS v4, `pdfjs-dist`, Electron (optional desktop shell)
- **Backend**: Python 3.10+, FastAPI, Uvicorn
- **Core Processing Libraries**: `pypdf`, `pymupdf`, `pytesseract`, `pdf2image`, `img2pdf`, `Pillow`, `opencv-python`, `numpy`

### Desktop vs. Web Mode
- **Desktop (Electron)**: Uses IPC (`dialog:openFiles`) and local path bypass (`file_path` / `files_path`) so large files never incur HTTP upload serialization overhead.
- **Web (Docker)**: Disables local path bypass (`CLEARSIGHT_ALLOW_LOCAL_PATHS=false`), serves the built React app from FastAPI (`CLEARSIGHT_STATIC_DIR`), and uses standard multipart file uploads + `ws://`/`wss://` progress sockets.

## System Prerequisites (Local / Offline)

To run the backend locally (or use offline OCR in the desktop app), the host machine needs:

1. **Poppler Utilities** (`pdftoppm`):
   - **Debian/Ubuntu**: `sudo apt install poppler-utils`
   - **Fedora/RHEL**: `sudo dnf install poppler-utils`
   - **Arch**: `sudo pacman -S poppler`
   - **macOS**: `brew install poppler`
   - **Windows**: Set `POPPLER_PATH` to the Poppler `/bin` directory.
2. **Tesseract OCR** (`tesseract`):
   - **Debian/Ubuntu**: `sudo apt install tesseract-ocr`
   - **Fedora/RHEL**: `sudo dnf install tesseract`
   - **Arch**: `sudo pacman -S tesseract`
   - **macOS**: `brew install tesseract`
   - **Windows**: Install Tesseract OCR and ensure it's on `PATH` (or set `TESSDATA_PREFIX` for extra languages).

## Running with Docker (Web Mode)

```bash
docker compose up --build
```

Then open `http://localhost:8000`.

## Development Setup

### 1. Backend
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Frontend & Electron
```bash
cd frontend
npm install --legacy-peer-deps
npm run dev
```
