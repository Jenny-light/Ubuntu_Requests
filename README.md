# 🖼️ Image Fetcher_

A Python script that downloads images from URLs with safety checks, duplicate prevention, and organized storage the web into an organized folder.  
It follows **Ubuntu principles** — **Community**, **Respect**, **Sharing**, and **Practicality** — by handling errors gracefully, organizing downloads, and providing a practical way to fetch and share images.  

---

## ✨ Features

- ✅ Prompt user for one or multiple **image URLs** (comma-separated)  
- ✅ Creates organized directory structure
- ✅ Downloads and saves images in **binary mode**  
- ✅ Handles **HTTP errors** and **timeouts** gracefully  
- ✅ Checks **Content-Type** header to ensure the URL is an image  
- ✅ Avoids saving **duplicate images** using MD5 hashing  
- ✅ Generates filenames when missing from the URL  
- ✅ Works with **PNG, JPG, GIF, and other image formats**  

---

## 🚀 Usage

### 1. Clone the repository
```bash
git clone https://github.com/Jenny-light/Ubuntu_Requests.git
cd fetched-images-downloader
```

### 2. Install required dependencies
```bash
pip install requests
```

### 3. Usage 
Run the script and provide image URLs when prompted: 
```bash
python week6assignment.py
```
You can provide multiple URLs separated by commas:
```bash
Enter image URLs (separated by commas): https://via.placeholder.com/150, https://upload.wikimedia.org/wikipedia/commons/3/3f/JPEG_example_flower.jpg

```

## 📂 File Structure
image-fetcher/
├── week6assignment.py  # Main script

├── Fetched_Images/   # Downloaded images (created automatically)

├── README.md         # This file


## Dependencies
Python 3.6+

requests library

## 🌍 Ubuntu Principles in Action

Community → Connects to the web community by fetching shared images

Respect → Handles invalid URLs and errors without crashing

Sharing → Organizes images neatly in one folder for reuse or sharing

Practicality → Solves a real-world need of bulk image downloading

## ⚠️ Security Precautions

When downloading files from unknown sources:

Always check the file type using Content-Type headers

Be careful with untrusted URLs (avoid executing or opening files blindly)

Use antivirus/malware scanners if downloading from unknown sources

## 🔮 Possible Improvements

Add a progress bar for large image downloads (tqdm)

Add support for downloading from a text/CSV file of URLs

Implement async downloading for faster performance

## Contributing
Fork the repository

Create a feature branch (git checkout -b feature/amazing-feature)

Commit your changes (git commit -m 'Add amazing feature')

Push to the branch (git push origin feature/amazing-feature)

Open a Pull Request

## 📜 License

This project is open-source and available under the MIT License

## Disclaimer
Use this tool responsibly and only download images you have permission to access. Respect copyright laws and website terms of service. 

## ✨ Author

Jennifer Omoregie 
jennylightomoregie@gmail.com


