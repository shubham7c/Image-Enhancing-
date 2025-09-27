# Image Enhancer — Starter (MVP)
## Overview
This project is an **MVP Image Enhancer**: React frontend + FastAPI backend.
- Frontend: React (Vite) app (lightweight) with a modern sky/black theme and glow effects.
- Backend: FastAPI with `dev` enhancement (Pillow) so you can run locally without GPU or API keys.
- Upload an image, get an enhanced image back, and compare with a before/after slider.

## Quick start (Linux / WSL / macOS)
1. Backend
   ```bash
   cd backend
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   uvicorn app.main:app --reload --port 8000
   ```
2. Frontend
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
3. Open frontend (usually http://localhost:5173) and test upload.

## Notes
- Backend runs in `dev` mode by default (no external API). To integrate Replicate/HuggingFace later, set `ENHANCE_MODE` env var.
- This starter uses plain CSS for theme (sky + black + glow). No Tailwind to keep setup simple.
"# Image-Enhancing-" 
"# Image-Enhancing-" 
"# Image-Enhancing-" 
