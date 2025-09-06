# Ubuntu_Requests

This repository contains `fetch_image.py` — a Python tool that:
- Prompts the user for a URL containing an image
- Creates a directory called `Fetched_Images` if it does not exist
- Downloads the image using `requests`
- Saves the image (binary mode) with a reasonable filename
- Handles HTTP and network errors gracefully

---

## Quick start

1. (Optional) Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate

2. Install dependencies:

pip install requests


3. Run the script:

python3 fetch_image.py


4. When prompted, paste an image URL, e.g.:

https://via.placeholder.com/600

https://upload.wikimedia.org/wikipedia/commons/4/47/PNG_transparency_demonstration_1.png