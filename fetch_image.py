#!/usr/bin/env python3
"""
fetch_image.py
Prompt the user for an image URL, download it to ./Fetched_Images, and save it with a sensible filename.
Implements:
- uses requests
- checks HTTP errors
- uses os.makedirs(..., exist_ok=True)
- extracts filename from URL or generates one
- saves in binary mode
- handles errors gracefully
"""

import os
import sys
import uuid
import mimetypes
import urllib.parse
from pathlib import Path

try:
    import requests
except ImportError:
    print("The 'requests' library is required. Install it with: pip install requests")
    sys.exit(1)


def get_ext_from_content_type(content_type: str) -> str:
    """Return a sane file extension for an image content-type."""
    if not content_type:
        return ".jpg"
    ext = mimetypes.guess_extension(content_type.split(';')[0].strip())
    if ext in (".jpe",):
        return ".jpg"
    if ext:
        return ext
    mapping = {
        'image/jpeg': '.jpg',
        'image/png': '.png',
        'image/gif': '.gif',
        'image/webp': '.webp',
        'image/bmp': '.bmp',
        'image/svg+xml': '.svg',
    }
    return mapping.get(content_type.split(';')[0].strip(), '.jpg')


def sanitize_filename(name: str) -> str:
    """Make filename safe by removing query strings and problematic chars."""
    name = urllib.parse.unquote(name)
    invalid_chars = '\\/:*?"<>|'
    for ch in invalid_chars:
        name = name.replace(ch, '_')
    return name.strip()


def choose_filename(url: str, content_type: str) -> str:
    """Choose a filename using the URL path or a generated name with proper extension."""
    parsed = urllib.parse.urlparse(url)
    candidate = os.path.basename(parsed.path)
    candidate = sanitize_filename(candidate)
    ext = get_ext_from_content_type(content_type)
    if candidate and '.' in candidate:
        if os.path.splitext(candidate)[1] == '':
            candidate = candidate + ext
        return candidate
    return f"image_{uuid.uuid4().hex}{ext}"


def download_image(url: str, dest_dir: str = 'Fetched_Images', timeout: int = 10):
    """Download an image and save to dest_dir. Returns the saved filepath on success."""
    headers = {'User-Agent': 'Mozilla/5.0 (compatible; Ubuntu_Requests/1.0)'}
    try:
        with requests.get(url, stream=True, timeout=timeout, headers=headers) as r:
            r.raise_for_status()
            content_type = r.headers.get('Content-Type', '').lower()
            if not content_type.startswith('image'):
                raise ValueError(f"URL does not point to an image (Content-Type: {content_type})")
            filename = choose_filename(url, content_type)
            os.makedirs(dest_dir, exist_ok=True)
            filepath = os.path.join(dest_dir, filename)
            total_bytes = 0
            with open(filepath, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        total_bytes += len(chunk)
            return filepath, total_bytes
    except requests.exceptions.RequestException as re:
        raise ConnectionError(f"Network / HTTP error while fetching the image: {re}") from re


def main():
    try:
        url = input("Enter the image URL: ").strip()
        if not url:
            print("No URL entered. Exiting.")
            return
        print("Downloading... (this may take a few seconds)")
        saved_path, size = download_image(url, dest_dir='Fetched_Images')
        print(f"✅ Success! Saved to: {saved_path}")
        print(f"Downloaded {size} bytes.")
    except ValueError as ve:
        print(f"⚠️ Input error: {ve}")
    except ConnectionError as ce:
        print(f"❌ Download failed: {ce}")
    except KeyboardInterrupt:
        print("Cancelled by user.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == '__main__':
    main()
