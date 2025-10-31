import os
import re
from PIL import Image

def create_pdfs_from_folders(root_dir="downloaded_images", output_dir="pdf_output"):
    os.makedirs(output_dir, exist_ok=True)

    # Regex to extract "Chapter 1113" from filenames
    chapter_regex = re.compile(r"Chapter\s*(\d+)", re.IGNORECASE)

    # for subdir in sorted(os.listdir(root_dir)):
    # folder_path = os.path.join(root_dir, subdir)
    folder_path = "/home/irfan/Documents/one-piece-downloader/downloaded_images/w045.1piecemanga.com_manga_one-piece-chapter-1151-5"
    # if not os.path.isdir(folder_path):
    #     continue

    # print(f"\n📄 Creating PDF from folder: {subdir}")

    # Collect and sort image files
    image_files = sorted([
        os.path.join(folder_path, f)
        for f in os.listdir(folder_path)
        if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))
    ])

    if not image_files:
        print("⚠️ No images found in this folder, skipping.")
        # continue

    # Try to detect the chapter number from the first image filename
    first_name = os.path.basename(image_files[0])
    match = chapter_regex.search(first_name)

    # if match:
    #     chapter_number = match.group(1)
    #     pdf_name = f"One_Piece_Chapter_{chapter_number}.pdf"
    # else:
    #     pdf_name = f"One_Piece_{subdir}.pdf"
    pdf_name = "One_Piece_Chapter_1151_5.pdf"

    pdf_path = os.path.join(output_dir, pdf_name)

    # Load and convert all images to RGB
    images = []
    for img_path in image_files:
        try:
            img = Image.open(img_path).convert("RGB")
            images.append(img)
        except Exception as e:
            print(f"⚠️ Skipping {img_path}: {e}")

    if not images:
        print("⚠️ No valid images to save.")
        # continue

    try:
        images[0].save(pdf_path, save_all=True, append_images=images[1:])
        print(f"✅ Saved {pdf_path}")
    except Exception as e:
        print(f"❌ Failed to save {pdf_path}: {e}")

if __name__ == "__main__":
    create_pdfs_from_folders()
