import os
import shutil
from datetime import datetime
from PIL import Image
from PIL.ExifTags import TAGS

SOURCE_FOLDER = "images"
DEST_FOLDER   = "sorted_images"

def get_exif_creation_date(path):
    try:
        img = Image.open(path)
        info = img._getexif()
        if not info:
            return None

        for tag, value in info.items():
            name = TAGS.get(tag, tag)
            if name == "DateTimeOriginal":
                return datetime.strptime(value, "%Y:%m:%d %H:%M:%S")
    except:
        pass
    return None

def get_filesystem_date(path):
    ts = os.path.getctime(path)
    return datetime.fromtimestamp(ts)

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)

def main():
    ensure_dir(DEST_FOLDER)

    for filename in os.listdir(SOURCE_FOLDER):
        src_path = os.path.join(SOURCE_FOLDER, filename)

        if not os.path.isfile(src_path):
            continue

        ext = filename.lower()
        if not ext.endswith((".jpg", ".jpeg", ".png", ".heic")):
            continue

        date = get_exif_creation_date(src_path) or get_filesystem_date(src_path)

        # Folder format: YYYY-Mmm-DD (2024-Feb-02)
        folder_name = date.strftime("%Y-%b-%d")
        dest_folder = os.path.join(DEST_FOLDER, folder_name)
        ensure_dir(dest_folder)

        print(f"Moving: {filename} → {dest_folder}")
        shutil.move(src_path, dest_folder)

if __name__ == "__main__":
    main()