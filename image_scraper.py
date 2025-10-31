import os
import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

def scrape_images(urls, alt_pattern, output_dir="downloaded_images"):
    # Compile regex pattern for efficiency
    alt_regex = re.compile(alt_pattern, re.IGNORECASE)

    # Create output directory if it doesn’t exist
    os.makedirs(output_dir, exist_ok=True)

    for url in urls:
        print(f"\n🔍 Scraping {url}")
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
        except Exception as e:
            print(f"⚠️ Failed to fetch {url}: {e}")
            continue

        # Create a subfolder for this URL
        parsed = urlparse(url)
        safe_path = re.sub(r'[^a-zA-Z0-9_-]+', '_', parsed.path.strip('/'))
        folder_name = f"{parsed.netloc}_{safe_path or 'root'}"
        page_output_dir = os.path.join(output_dir, folder_name)
        os.makedirs(page_output_dir, exist_ok=True)


        soup = BeautifulSoup(response.text, "html.parser")

        for img_tag in soup.find_all("img"):
            alt_text = img_tag.get("alt", "")
            img_src = img_tag.get("src")

            # Skip if no src or alt doesn’t match
            if not img_src or not alt_regex.search(alt_text):
                continue

            # Resolve relative URLs
            img_url = urljoin(url, img_src)
            img_name = os.path.basename(img_url.split("?")[0])  # remove query params
            img_ext = img_name.split('.')[-1]
            save_path = os.path.join(page_output_dir, f'{alt_text}.{img_ext}')

            # Download image
            try:
                img_data = requests.get(img_url, timeout=10).content
                with open(save_path, "wb") as f:
                    f.write(img_data)
                print(f"✅ Downloaded: {img_name} (alt='{alt_text}')")
            except Exception as e:
                print(f"⚠️ Failed to download {img_url}: {e}")

if __name__ == "__main__":

    chapters = [x for x in range(1112, 1162)]
    chapters.append(1151.5)
    chapters.sort()

    # Example usage:
    urls_to_scrape = [
        f"https://w045.1piecemanga.com/manga/one-piece-chapter-{x}/" for x in chapters
    ]

    # Example: match any alt text containing 'logo' or 'banner'
    alt_text_pattern = r"^One Piece, Chapter \d+ image \d+$"

    scrape_images(urls_to_scrape, alt_text_pattern)
