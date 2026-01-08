# FFmpeg Installation Guide

FFmpeg is required to convert YouTube videos to MP3 format. Here's how to install it:

## Windows

### Option 1: Using Chocolatey (Recommended)

If you have [Chocolatey](https://chocolatey.org/) installed:

```bash
choco install ffmpeg
```

### Option 2: Manual Installation

1. Download FFmpeg from: https://www.gyan.dev/ffmpeg/builds/
2. Choose "ffmpeg-release-essentials.zip"
3. Extract the ZIP file to `C:\ffmpeg`
4. Add to PATH:
   - Open "Environment Variables"
   - Edit "Path" under System Variables
   - Add: `C:\ffmpeg\bin`
   - Click OK
5. Restart your terminal
6. Verify: `ffmpeg -version`

### Option 3: Using Scoop

```bash
scoop install ffmpeg
```

## Mac

### Using Homebrew (Recommended)

```bash
brew install ffmpeg
```

### Using MacPorts

```bash
sudo port install ffmpeg
```

## Linux

### Ubuntu/Debian

```bash
sudo apt update
sudo apt install ffmpeg
```

### Fedora

```bash
sudo dnf install ffmpeg
```

### Arch Linux

```bash
sudo pacman -S ffmpeg
```

## Verify Installation

After installing, verify it works:

```bash
ffmpeg -version
```

You should see version information and configuration details.

## Why is FFmpeg needed?

- **yt-dlp** downloads video/audio from YouTube
- **FFmpeg** converts the audio to MP3 format
- **FFmpeg** also embeds metadata (artist, title, album) into MP3 files

## Troubleshooting

### "ffmpeg not found" error

**Windows:**
- Make sure FFmpeg is in your PATH
- Restart your terminal/command prompt
- Try running `where ffmpeg` to see if it's found

**Mac/Linux:**
- Run `which ffmpeg` to verify installation
- Make sure your package manager installation completed successfully

### Permission errors

**Mac/Linux:**
- You may need sudo privileges
- Try: `sudo brew install ffmpeg` or `sudo apt install ffmpeg`

### Download fails silently

- Check if FFmpeg is accessible: `ffmpeg -version`
- Check Python can find it:
  ```python
  import subprocess
  subprocess.run(['ffmpeg', '-version'])
  ```

## Alternative: Portable FFmpeg

If you can't install FFmpeg system-wide, you can:

1. Download FFmpeg binary
2. Place it in your project folder
3. Update `youtube_handler.py` to specify FFmpeg location:

```python
ydl_opts = {
    'ffmpeg_location': './ffmpeg/bin',
    # ... other options
}
```

## Still Having Issues?

If FFmpeg installation is causing problems, you can:

1. Use a different audio format (like M4A) that doesn't require FFmpeg
2. Download as video and convert later using online tools
3. Use a different download tool

See the main README.md for more troubleshooting tips.
