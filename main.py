import requests
import os
from urllib.parse import urlparse
import hashlib

def sanitize_filename(filename: str) -> str:
    """Ensure filename is safe for saving on all systems."""
    return "".join(c for c in filename if c.isalnum() or c in (' ', '.', '_', '-')).rstrip()

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter one or more image URLs (separated by spaces): ").split()

    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    # Track downloaded file hashes to prevent duplicates
    downloaded_hashes = set()

    for url in urls:
        try:
            response = requests.get(url, timeout=10, stream=True)
            response.raise_for_status()

            # Check Content-Type header to confirm it's an image
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"Skipped (not an image): {url}")
                continue

            # Extract filename from URL
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)

            # Default filename if none found
            if not filename:
                filename = "downloaded_image.jpg"

            filename = sanitize_filename(filename)
            filepath = os.path.join(save_dir, filename)

            # Avoid duplicate downloads
            file_bytes = response.content
            file_hash = hashlib.md5(file_bytes).hexdigest()

            if file_hash in downloaded_hashes:
                print(f"✗ Skipped duplicate: {filename}")
                continue

            downloaded_hashes.add(file_hash)

            # Save image
            with open(filepath, "wb") as f:
                f.write(file_bytes)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred: {e}")

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
