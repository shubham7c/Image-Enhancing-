import os, uuid
from PIL import Image, ImageEnhance

def save_upload_tmp(upload_file, tmp_dir=None):
    if tmp_dir is None:
        tmp_dir = os.path.join(os.getcwd(), "uploads")
    os.makedirs(tmp_dir, exist_ok=True)
    ext = os.path.splitext(upload_file.filename)[1] or ".jpg"
    fname = f"{uuid.uuid4().hex}{ext}"
    path = os.path.join(tmp_dir, fname)
    with open(path, "wb") as f:
        f.write(upload_file.file.read())
    return path

def validate_image(path, max_size_mb=12):
    try:
        with Image.open(path) as img:
            img.verify()
        st = os.stat(path)
        if st.st_size > max_size_mb*1024*1024:
            return False, "File too large"
        return True, None
    except Exception as e:
        return False, str(e)

def enhance_image_dev(input_path, scale=2):
    out_path = input_path + ".enhanced.png"
    with Image.open(input_path) as img:
        new = img.convert("RGB")
        new = new.resize((max(1,new.width * scale), max(1,new.height * scale)), Image.LANCZOS)
        sharp = ImageEnhance.Sharpness(new).enhance(1.6)
        color = ImageEnhance.Color(sharp).enhance(1.08)
        contrast = ImageEnhance.Contrast(color).enhance(1.03)
        contrast.save(out_path, format="PNG", optimize=True)
    return out_path
