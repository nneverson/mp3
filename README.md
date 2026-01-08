# 🎵 Apple Music to MP3 Converter

A web application that exports your Apple Music library to JSON and downloads songs from YouTube as MP3 files.

## Features

- ✅ **Apple Music Integration** - Connect to your Apple Music account via MusicKit API
- ✅ **Library Export** - Fetch and export your entire music library to JSON format
- ✅ **Song Metadata** - Captures title, artist, album, duration, genre, and release date
- ✅ **Web Interface** - Clean, modern UI for easy navigation
- 🚧 **YouTube Search** - Find matching songs on YouTube (coming soon)
- 🚧 **MP3 Download** - Download songs as MP3 files using yt-dlp (coming soon)

## Quick Start

### 1. Clone or Download

```bash
cd C:\Users\Neely\Projects\mp3
```

### 2. Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### 3. Configure Apple Music API

⚠️ **Important:** You need an Apple Developer account ($99/year) to use the Apple Music API.

See **[SETUP.md](SETUP.md)** for detailed instructions on:
- Enrolling in Apple Developer Program
- Creating MusicKit identifier and private key
- Generating developer token

Quick configuration:
```bash
# Copy environment template
cp .env.example .env

# Edit .env with your credentials
# Then generate developer token
python generate_token.py
```

### 4. Run the Application

```bash
python app.py
```

Visit: `http://localhost:5000`

## Usage

### Exporting Your Library

1. Click **"Connect to Apple Music"**
2. Sign in with your Apple ID when prompted
3. Grant permission to access your library
4. Click **"Fetch My Library"** to retrieve all songs
5. Click **"Export to JSON"** to save and download

### JSON Format

Exported files are saved in the `exports/` directory with this structure:

```json
{
  "exported_at": "2024-01-03T10:30:00",
  "total_songs": 1523,
  "songs": [
    {
      "title": "Song Name",
      "artist": "Artist Name",
      "album": "Album Name",
      "duration": 240000,
      "genre": "Pop, Rock",
      "releaseDate": "2023-01-15"
    }
  ]
}
```

## Project Structure

```
mp3/
├── app.py                  # Flask backend server
├── generate_token.py       # Apple Music token generator
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── SETUP.md               # Detailed setup instructions
├── templates/
│   └── index.html         # Web interface
├── exports/               # Exported JSON files (generated)
└── downloads/             # MP3 downloads (coming soon)
```

## API Endpoints

- `GET /` - Main application page
- `POST /api/save-library` - Save library to JSON
  - Body: `{ "songs": [...] }`
  - Returns: `{ "success": true, "filename": "...", "total_songs": 123 }`
- `GET /api/download-export/<filename>` - Download exported JSON file
- `GET /api/exports` - List all exported files

## Future Features (Phase 2)

### YouTube Integration

The next phase will add:

- 🔍 **Smart Search** - Find matching YouTube videos for each song
- 📥 **Batch Download** - Download multiple songs as MP3 files
- 🎚️ **Quality Options** - Choose audio quality (128kbps, 192kbps, 320kbps)
- 📝 **ID3 Tags** - Automatically tag MP3s with metadata
- 📊 **Progress Tracking** - Real-time download progress
- ⚠️ **Error Handling** - Retry failed downloads, skip unavailable songs

### Planned Endpoints

- `POST /api/search-youtube` - Search YouTube for a song
- `POST /api/download-song` - Download single song as MP3
- `POST /api/download-library` - Batch download entire library
- `GET /api/download-status/<job_id>` - Check download progress

## Technical Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript, MusicKit JS
- **APIs:** Apple Music API, YouTube Data API (planned)
- **Download:** yt-dlp
- **Authentication:** JWT (JSON Web Tokens)

## Security & Privacy

- 🔒 Apple Music authentication uses OAuth 2.0
- 🔐 Developer tokens stored securely in `.env` (not in version control)
- 🚫 No user data is stored on the server
- ✅ All processing happens locally on your machine

## Troubleshooting

### Common Issues

**"Invalid token" error:**
- Verify your developer token in `templates/index.html`
- Tokens expire after 6 months - regenerate with `python generate_token.py`

**"Authorization failed":**
- Ensure you're signed into Apple Music in your browser
- Check that your Apple Music subscription is active

**Import errors:**
- Make sure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

See **[SETUP.md](SETUP.md)** for more detailed troubleshooting.

## Legal Notice

This tool is for personal use only. Users must:
- Have an active Apple Music subscription
- Own or have rights to download the music
- Comply with YouTube's Terms of Service
- Respect copyright laws in their jurisdiction

Downloaded music should only be used for personal, non-commercial purposes.

## Contributing

This is a personal project, but suggestions are welcome! Feel free to:
- Report bugs
- Suggest features
- Share improvements

## License

MIT License - See LICENSE file for details

## Support

For issues or questions:
1. Check **[SETUP.md](SETUP.md)** for setup help
2. Review the troubleshooting section above
3. Check the browser console for error messages

---

Made with ❤️ for music lovers who want to own their music library
