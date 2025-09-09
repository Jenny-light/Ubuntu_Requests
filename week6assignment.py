import os
import requests
import hashlib
from urllib.parse import urlparse, unquote
from pathlib import Path

def create_directory(directory):
    """Create directory if it doesn't exist"""
    os.makedirs(directory, exist_ok=True)

def get_valid_filename(url):
    """Extract filename from URL or generate one"""
    parsed = urlparse(url)
    filename = unquote(Path(parsed.path).name)
    if not filename:
        # Generate filename using URL hash if no filename found
        filename = hashlib.md5(url.encode()).hexdigest() + '.jpg'
    return filename

def is_duplicate(content, directory):
    """Check if image already exists using content hash"""
    content_hash = hashlib.md5(content).hexdigest()
    for existing_file in directory.iterdir():
        if existing_file.is_file():
            with open(existing_file, 'rb') as f:
                if hashlib.md5(f.read()).hexdigest() == content_hash:
                    return True
    return False

def download_image(url, directory):
    """Download and save image from URL with safety checks"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        with requests.get(url, headers=headers, stream=True, timeout=10) as response:
            response.raise_for_status()
            
            # Security checks
            content_type = response.headers.get('Content-Type', '')
            if not content_type.startswith('image/'):
                raise ValueError(f"URL does not point to an image (Content-Type: {content_type})")
            
            content_length = int(response.headers.get('Content-Length', 0))
            if content_length > 10 * 1024 * 1024:  # 10MB limit
                raise ValueError("File size exceeds safety limit (10MB)")
            
            content = response.content
            filename = get_valid_filename(url)
            save_path = directory / filename

            # Prevent duplicates
            if is_duplicate(content, directory):
                print(f"Skipping duplicate image: {filename}")
                return

            with open(save_path, 'wb') as f:
                f.write(content)
            print(f"Successfully downloaded: {filename}")

    except requests.exceptions.RequestException as e:
        print(f"Error downloading {url}: {str(e)}")
    except Exception as e:
        print(f"Error processing {url}: {str(e)}")

def main():
    """Main function to handle user input and process URLs"""
    directory = Path("Fetched_Images")
    create_directory(directory)

    urls_input = input("Enter image URLs (separated by commas): ").strip()
    urls = [url.strip() for url in urls_input.split(',') if url.strip()]

    for url in urls:
        download_image(url, directory)

if __name__ == "__main__":
    main()