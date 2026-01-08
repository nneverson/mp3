# Quick Start Guide

Get your Apple Music to MP3 converter running in minutes!

## 1. Install Python

Make sure you have Python 3.8+ installed:
```bash
python --version
```

If not installed, download from: https://www.python.org/downloads/

## 2. Run the Application

### Windows
Double-click `start.bat` or run:
```bash
start.bat
```

### Mac/Linux
```bash
chmod +x start.sh
./start.sh
```

Or manually:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## 3. Open in Browser

Visit: http://localhost:5000

## 4. Configure Apple Music API (Required)

Before you can use the app, you need Apple Music API credentials:

1. **Quick**: See if you can borrow credentials from a friend/colleague
2. **Full Setup**: Follow the detailed guide in [SETUP.md](SETUP.md)

### Minimal Setup Steps:

1. Enroll in Apple Developer Program ($99/year)
2. Create MusicKit identifier
3. Download private key (.p8 file)
4. Copy `.env.example` to `.env`
5. Run `python generate_token.py`
6. Copy token into `templates/index.html`

## 5. How to Use

### Step 1: Export Your Library

1. Go to http://localhost:5000
2. Click "Connect to Apple Music"
3. Sign in with your Apple ID
4. Click "Fetch My Library"
5. Click "Export to JSON" - saves to `exports/` folder

### Step 2: Download from YouTube

1. Click "Go to YouTube Downloader"
2. Click "Load Library JSON" and select your exported file
3. Click "Download All" or search individual songs
4. MP3 files will be saved to `downloads/` folder

## Features

✅ **Export Apple Music Library** - Get all your song data as JSON
✅ **YouTube Search** - Automatically find songs on YouTube
✅ **MP3 Download** - Download with metadata (artist, title, album)
✅ **Batch Processing** - Download entire library automatically
✅ **Progress Tracking** - See download status in real-time

## File Structure

```
mp3/
├── app.py                  # Flask server
├── youtube_handler.py      # YouTube download logic
├── generate_token.py       # Token generator
├── start.bat              # Windows launcher
├── templates/
│   ├── index.html         # Library export page
│   └── download.html      # YouTube download page
├── exports/               # Exported JSON files
└── downloads/             # Downloaded MP3 files
```

## Troubleshooting

**"Module not found" errors:**
```bash
pip install -r requirements.txt
```

**"Invalid token" error:**
- Make sure you've generated a developer token
- Check that it's correctly pasted in `templates/index.html`
- Tokens expire after 6 months

**"Failed to download" errors:**
- Some songs may not be available on YouTube
- Try searching manually and selecting a different version
- Check your internet connection

**FFmpeg errors:**
- yt-dlp requires FFmpeg for MP3 conversion
- Download from: https://ffmpeg.org/download.html
- Add to your system PATH

## Dependencies

The app uses:
- **Flask** - Web framework
- **MusicKit JS** - Apple Music API
- **yt-dlp** - YouTube downloader
- **PyJWT** - Token generation

## Legal Notice

This tool is for **personal use only**. Make sure you:
- Have an active Apple Music subscription
- Own or have rights to the music
- Comply with YouTube's Terms of Service
- Respect copyright laws

## Need Help?

1. Check [SETUP.md](SETUP.md) for detailed setup instructions
2. Check [README.md](README.md) for full documentation
3. Review the troubleshooting section above
4. Check the browser console for error messages

## What's Next?

Once you've downloaded your music:
- Organize your MP3 collection
- Create playlists
- Transfer to your music player
- Back up your library

---

**Pro Tip:** Start with a small test (5-10 songs) before downloading your entire library!
