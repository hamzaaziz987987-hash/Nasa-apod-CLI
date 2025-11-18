 NASA APOD CLI Downloader

A simple, fast, and beautiful command-line tool to download NASA's **Astronomy Picture of the Day (APOD)** for any date.

Images are automatically saved and organized on your Desktop:  
`~/Desktop/nasa_apod/YYYY_MM/2025-11-16.jpg`

No duplicates. No hassle. Just stunning space photos every day.

## Features

- Download any APOD from **1995-06-16** to today
- Automatic folder creation by year & month
- Duplicate protection (won’t download twice)
- Clean, colorful output with a nice info table
- Powered by `typer`, `rich`, and `requests`

## Screenshot

```bash
$ python main.py 2024-07-20

┌────────────────────────────┐
│     NASA APOD Result       │
├────────────────────────────┤
│ Date   2024-07-20          │
│ Title  The Tadpoles of IC 410 │
│ URL    https://apod.nasa...│
└────────────────────────────┘

Saved: /Users/hamza/Desktop/nasa_apod/2024_07/2024-07-20.jpg
Installation
Bashgit clone https://github.com/yourusername/nasa-apod-cli.git
cd nasa-apod-cli
pip install requests typer[all] rich
Usage
Bashpython main.py YYYY-MM-DD
Example:
Bashpython main.py 2025-11-16
python main.py 1995-06-20   # First ever APOD!
Get Your Own NASA API Key (Recommended)
The included demo key works, but has strict rate limits.
Get your free personal key instantly here → https://api.nasa.gov/
Then replace this line in main.py:
Pythonapi_key = "wJeapwipTtpHAyJhhCPYNbd191lKMe2zmpugizgF"
with your own key.
Project Structure
textnasa-apod-cli/
├── main.py      → CLI entry point & pretty output
├── client.py    → Fetches image from NASA API
├── storage.py   → Saves images + duplicate protection
└── README.md    → This file
