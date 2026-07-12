import uuid
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps, UnidentifiedImageError

# Absolute path anchored to this file's location — works regardless of where uvicorn is launched from
BASE_DIR = Path(__file__).resolve().parent
PROFILE_PIC_DIR = BASE_DIR / "media" / "profile_pics"
PROFILE_PIC_DIR.mkdir(parents=True, exist_ok=True)  # ensure dir exists at startup


# the brief explanation of below function is as below:
# 1. The function takes image content in bytes as input.
# 2. It opens the image using PIL and converts it to RGB if it's not already (handles RGBA, P, L, CMYK, etc.).
# 3. It crops the image to a square of 400x400 pixels using ImageOps.fit, which maintains the aspect ratio and centers the crop.
# 4. It generates a unique filename using uuid4 and saves the processed image in the specified directory with JPEG format and quality of 85.

def process_profile_image(content: bytes) -> str:
    try:
        # Open the image from bytes
        image = Image.open(BytesIO(content))
        image.verify()  # check for corrupt data
        image = Image.open(BytesIO(content))  # re-open after verify (verify closes the file)
    except (UnidentifiedImageError, Exception) as e:
        raise ValueError(f"Invalid or unsupported image file: {e}")

    # Convert to RGB if necessary (covers RGBA, P, L, CMYK, LA, etc.)
    if image.mode != "RGB":
        image = image.convert("RGB")

    # Crop and resize to a square
    image = ImageOps.fit(image, (300, 300), Image.Resampling.LANCZOS)

    # Generate unique filename and save
    filename = f"{uuid.uuid4().hex}.jpg"
    filepath = PROFILE_PIC_DIR / filename
    image.save(filepath, format="JPEG", quality=85,optimize=True, progressive=True)

    return str(filepath)


def del_profile_image(filename:str|None)->None:
    if filename is not None:
        filepath = PROFILE_PIC_DIR / filename
        if filepath.exists():
            try:
                filepath.unlink()
                print(f"✅ Deleted old profile image: {filepath}")
            except Exception as e:
                print(f"❌ Error deleting old profile image {filepath}: {e}")
        else:
            print(f"⚠️ Old profile image not found for deletion: {filepath}")
