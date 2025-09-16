import os
import requests
from urllib.parse import urlparse
from pathlib import Path

def fetch_image(url: str, save_dir: str = "Fetched_Images"):
    
    try:
        # Make HTTP request
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Raise HTTPError for bad status codes
        
        # Ensure Content-Type is an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"⚠️ The URL does not point to an image (Content-Type: {content_type}).")
            return
        
        # Create directory for storing images
        os.makedirs(save_dir, exist_ok=True)

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename in URL, generate one
        if not filename:
            ext = content_type.split("/")[-1]
            filename = f"downloaded_image.{ext}"

        # Ensure unique filename if already exists
        save_path = Path(save_dir) / filename
        counter = 1
        while save_path.exists():
            save_path = Path(save_dir) / f"{save_path.stem}_{counter}{save_path.suffix}"
            counter += 1

        # Save the image in binary mode
        with open(save_path, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✅ Image saved successfully: {save_path}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL format. Please include http:// or https://")
    except requests.exceptions.Timeout:
        print("❌ Connection timed out. Please try again.")
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to fetch image: {e}")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    url = input("Enter the image URL: ").strip()
    fetch_image(url)
