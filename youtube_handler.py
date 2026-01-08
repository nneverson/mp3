"""
YouTube Search and Download Handler

This module handles searching for songs on YouTube and downloading them as MP3 files.
"""

import yt_dlp
import os
import re
from typing import Dict, List, Optional


class YouTubeHandler:
    """Handle YouTube search and download operations"""

    def __init__(self, download_dir='downloads'):
        self.download_dir = download_dir
        os.makedirs(download_dir, exist_ok=True)

    def search_song(self, song_title: str, artist: str, max_results: int = 5) -> List[Dict]:
        """
        Search YouTube for a song

        Args:
            song_title: The title of the song
            artist: The artist name
            max_results: Maximum number of results to return

        Returns:
            List of search results with video info
        """
        # Construct search query
        query = f"{artist} {song_title} official audio"

        # Configure yt-dlp for search
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': True,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Search YouTube
                search_results = ydl.extract_info(f"ytsearch{max_results}:{query}", download=False)

                if not search_results or 'entries' not in search_results:
                    return []

                # Format results
                results = []
                for entry in search_results['entries']:
                    if entry:
                        results.append({
                            'video_id': entry.get('id'),
                            'title': entry.get('title'),
                            'url': f"https://www.youtube.com/watch?v={entry.get('id')}",
                            'duration': entry.get('duration', 0),
                            'channel': entry.get('channel', entry.get('uploader', 'Unknown')),
                        })

                return results

        except Exception as e:
            print(f"Search error: {e}")
            return []

    def download_as_mp3(
        self,
        video_url: str,
        song_title: str,
        artist: str,
        album: str = '',
        progress_callback=None
    ) -> Dict:
        """
        Download a YouTube video as MP3 with metadata

        Args:
            video_url: YouTube video URL
            song_title: Song title for filename and metadata
            artist: Artist name for metadata
            album: Album name for metadata
            progress_callback: Optional callback function for progress updates

        Returns:
            Dict with download status and file path
        """
        try:
            # Sanitize filename
            safe_filename = self._sanitize_filename(f"{artist} - {song_title}")

            # Configure yt-dlp options
            ydl_opts = {
                'format': 'bestaudio/best',
                'outtmpl': os.path.join(self.download_dir, f'{safe_filename}.%(ext)s'),
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }, {
                    'key': 'FFmpegMetadata',
                    'add_metadata': True,
                }],
                'writethumbnail': True,
                'embedthumbnail': True,
                'quiet': False,
                'no_warnings': False,
                'postprocessor_args': {
                    'FFmpegMetadata': [
                        '-metadata', f'title={song_title}',
                        '-metadata', f'artist={artist}',
                    ] + (['-metadata', f'album={album}'] if album else [])
                },
            }

            # Add progress hook if callback provided
            if progress_callback:
                ydl_opts['progress_hooks'] = [progress_callback]

            # Download and convert
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(video_url, download=True)

                # Get the final file path
                output_path = os.path.join(self.download_dir, f'{safe_filename}.mp3')

                return {
                    'success': True,
                    'file_path': output_path,
                    'filename': f'{safe_filename}.mp3',
                    'title': info.get('title'),
                    'duration': info.get('duration'),
                }

        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }

    def _sanitize_filename(self, filename: str) -> str:
        """
        Remove invalid characters from filename

        Args:
            filename: Original filename

        Returns:
            Sanitized filename safe for filesystem
        """
        # Remove invalid characters
        filename = re.sub(r'[<>:"/\\|?*]', '', filename)
        # Replace multiple spaces with single space
        filename = re.sub(r'\s+', ' ', filename)
        # Trim and limit length
        filename = filename.strip()[:200]
        return filename

    def get_video_info(self, video_url: str) -> Optional[Dict]:
        """
        Get information about a YouTube video without downloading

        Args:
            video_url: YouTube video URL

        Returns:
            Dict with video information or None if error
        """
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(video_url, download=False)

                return {
                    'title': info.get('title'),
                    'duration': info.get('duration'),
                    'channel': info.get('channel', info.get('uploader')),
                    'view_count': info.get('view_count'),
                    'upload_date': info.get('upload_date'),
                    'description': info.get('description'),
                }

        except Exception as e:
            print(f"Error getting video info: {e}")
            return None
