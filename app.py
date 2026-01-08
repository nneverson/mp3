from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import json
import os
from datetime import datetime
from dotenv import load_dotenv
from youtube_handler import YouTubeHandler

load_dotenv()

app = Flask(__name__)
CORS(app)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

# Directory to store exported libraries and downloads
EXPORT_DIR = 'exports'
DOWNLOAD_DIR = 'downloads'
os.makedirs(EXPORT_DIR, exist_ok=True)
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# Initialize YouTube handler
youtube = YouTubeHandler(download_dir=DOWNLOAD_DIR)


@app.route('/')
def index():
    """Serve the main application page"""
    return render_template('index.html')


@app.route('/download')
def download_page():
    """Serve the YouTube download page"""
    return render_template('download.html')


@app.route('/api/save-library', methods=['POST'])
def save_library():
    """Save the user's Apple Music library to a JSON file"""
    try:
        data = request.json
        songs = data.get('songs', [])

        if not songs:
            return jsonify({'error': 'No songs provided'}), 400

        # Create filename with timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'apple_music_library_{timestamp}.json'
        filepath = os.path.join(EXPORT_DIR, filename)

        # Prepare library data
        library_data = {
            'exported_at': datetime.now().isoformat(),
            'total_songs': len(songs),
            'songs': songs
        }

        # Save to JSON file
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(library_data, f, indent=2, ensure_ascii=False)

        return jsonify({
            'success': True,
            'filename': filename,
            'total_songs': len(songs),
            'filepath': filepath
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/download-export/<filename>')
def download_export(filename):
    """Download a specific export file"""
    try:
        filepath = os.path.join(EXPORT_DIR, filename)
        if not os.path.exists(filepath):
            return jsonify({'error': 'File not found'}), 404

        return send_file(filepath, as_attachment=True)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/exports')
def list_exports():
    """List all exported library files"""
    try:
        files = []
        for filename in os.listdir(EXPORT_DIR):
            if filename.endswith('.json'):
                filepath = os.path.join(EXPORT_DIR, filename)
                stat = os.stat(filepath)
                files.append({
                    'filename': filename,
                    'size': stat.st_size,
                    'created': datetime.fromtimestamp(stat.st_ctime).isoformat()
                })

        # Sort by creation time, newest first
        files.sort(key=lambda x: x['created'], reverse=True)

        return jsonify({'exports': files})

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/search-youtube', methods=['POST'])
def search_youtube():
    """Search YouTube for a specific song"""
    try:
        data = request.json
        title = data.get('title')
        artist = data.get('artist', '')
        max_results = data.get('max_results', 5)

        if not title:
            return jsonify({'error': 'Song title is required'}), 400

        # Search YouTube
        results = youtube.search_song(title, artist, max_results)

        return jsonify({
            'success': True,
            'results': results,
            'count': len(results)
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/download-song', methods=['POST'])
def download_song():
    """Download a single song from YouTube as MP3"""
    try:
        data = request.json
        video_url = data.get('video_url')
        title = data.get('title', 'Unknown')
        artist = data.get('artist', 'Unknown')
        album = data.get('album', '')

        if not video_url:
            return jsonify({'error': 'Video URL is required'}), 400

        # Download the song
        result = youtube.download_as_mp3(
            video_url=video_url,
            song_title=title,
            artist=artist,
            album=album
        )

        if result['success']:
            return jsonify({
                'success': True,
                'filename': result['filename'],
                'file_path': result['file_path']
            })
        else:
            return jsonify({
                'success': False,
                'error': result['error']
            }), 500

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/download-mp3/<filename>')
def download_mp3(filename):
    """Download a specific MP3 file"""
    try:
        filepath = os.path.join(DOWNLOAD_DIR, filename)
        if not os.path.exists(filepath):
            return jsonify({'error': 'File not found'}), 404

        return send_file(filepath, as_attachment=True)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/downloads')
def list_downloads():
    """List all downloaded MP3 files"""
    try:
        files = []
        for filename in os.listdir(DOWNLOAD_DIR):
            if filename.endswith('.mp3'):
                filepath = os.path.join(DOWNLOAD_DIR, filename)
                stat = os.stat(filepath)
                files.append({
                    'filename': filename,
                    'size': stat.st_size,
                    'size_mb': round(stat.st_size / (1024 * 1024), 2),
                    'created': datetime.fromtimestamp(stat.st_ctime).isoformat()
                })

        # Sort by creation time, newest first
        files.sort(key=lambda x: x['created'], reverse=True)

        return jsonify({'downloads': files})

    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
