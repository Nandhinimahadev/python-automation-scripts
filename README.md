# Python Automation Scripts

A collection of small but useful Python automation scripts to simplify everyday tasks.

## Scripts
-**File Organizer** → Organize files into folders by extension.  
-**Image Converter** → Convert images between PNG/JPG.  
-**News Scraper** → Scrape latest headlines from BBC News.  
-**Email Sender** → Send emails with optional attachments.  

---

## Setup
```bash
# Clone repository
git clone https://github.com/<your-username>/python-automation-scripts.git
cd python-automation-scripts

# Create virtual environment
python -m venv venv

# Activate environment
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt


Run the Scripts

Each script is independent. Run them as needed:

# File Organizer
python scripts/file_organizer.py

# Image Converter
python scripts/image_converter.py

# News Scraper
python scripts/news_scraper.py

# Email Sender
python scripts/email_sender.py


Requirements

Python 3.9+

Pillow

Requests

BeautifulSoup4


Future Enhancements

PDF merger/splitter

CSV → Excel converter

YouTube video downloader

Auto WhatsApp message sender