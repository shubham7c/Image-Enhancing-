from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import os
from .utils import save_upload_tmp, validate_image, enhance_image_dev
from .config import ENHANCE_MODE

app = FastAPI(title="Image Enhancer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok", "mode": ENHANCE_MODE}

@app.post("/enhance")
async def enhance(file: UploadFile = File(...)):
    tmp_path = save_upload_tmp(file)
    ok, err = validate_image(tmp_path)
    if not ok:
        raise HTTPException(status_code=400, detail=f"Invalid image: {err}")
    if ENHANCE_MODE == "dev":
        out = enhance_image_dev(tmp_path, scale=2)
        return FileResponse(out, media_type="image/png", filename=os.path.basename(out))
    else:
        raise HTTPException(status_code=501, detail="Only dev mode implemented in starter. Set ENHANCE_MODE=dev.")
