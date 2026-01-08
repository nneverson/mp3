# Apple Music Library Exporter - Setup Guide

This guide will walk you through setting up the Apple Music API credentials needed to run this application.

## Prerequisites

1. An Apple ID
2. Apple Developer Program membership ($99/year) - **Required for MusicKit API access**
3. Python 3.8 or higher installed

## Step 1: Apple Developer Account Setup

### 1.1 Enroll in Apple Developer Program

1. Go to [Apple Developer](https://developer.apple.com/programs/)
2. Sign in with your Apple ID
3. Enroll in the Apple Developer Program (requires payment)
4. Wait for approval (usually within 24 hours)

### 1.2 Create a MusicKit Identifier

1. Go to [Apple Developer Certificates, Identifiers & Profiles](https://developer.apple.com/account/resources/identifiers/list)
2. Click the **+** button to create a new identifier
3. Select **Media IDs** and click **Continue**
4. Enter a description (e.g., "Apple Music Library Exporter")
5. Enter an identifier (e.g., `com.yourname.musicexporter`)
6. Click **Continue** and then **Register**

### 1.3 Create a MusicKit Private Key

1. Go to [Keys section](https://developer.apple.com/account/resources/authkeys/list)
2. Click the **+** button
3. Enter a key name (e.g., "MusicKit Key")
4. Check the **MusicKit** checkbox
5. Click **Configure** next to MusicKit
6. Select the Media ID you created earlier
7. Click **Save**, then **Continue**, then **Register**
8. **Download the key file** (`.p8` file) - you can only download it once!
9. Note your **Key ID** (displayed on the download page)
10. Note your **Team ID** (found in the top right of the developer portal)

## Step 2: Generate Developer Token

You have two options for generating the developer token:

### Option A: Use the Python Script (Recommended)

1. Save your `.p8` key file to the project directory
2. Create a `.env` file from the example:
   ```bash
   cp .env.example .env
   ```
3. Edit `.env` and fill in your credentials:
   ```
   APPLE_TEAM_ID=YOUR_TEAM_ID
   APPLE_KEY_ID=YOUR_KEY_ID
   APPLE_PRIVATE_KEY_PATH=./AuthKey_XXXXXXXXXX.p8
   ```
4. Run the token generator script (create this next):
   ```bash
   python generate_token.py
   ```

### Option B: Use Online Tool

1. Use [Apple's JWT Token Generator](https://github.com/pelauimagineering/apple-music-token-generator)
2. Follow the instructions in that repository
3. Copy the generated token

## Step 3: Configure the Application

1. Open `templates/index.html`
2. Find this line:
   ```javascript
   developerToken: 'YOUR_DEVELOPER_TOKEN_HERE',
   ```
3. Replace `'YOUR_DEVELOPER_TOKEN_HERE'` with your generated token

**Note:** Developer tokens expire after 6 months. You'll need to regenerate them periodically.

## Step 4: Install Dependencies and Run

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   python app.py
   ```

5. Open your browser to: `http://localhost:5000`

## Step 5: Using the Application

1. Click **"Connect to Apple Music"** - this will open Apple's authorization dialog
2. Sign in with your Apple ID and grant permission
3. Click **"Fetch My Library"** - this will retrieve all songs from your library
4. Click **"Export to JSON"** - this will save your library to a JSON file and download it

## Troubleshooting

### "Invalid token" error
- Check that your developer token is correct
- Ensure your token hasn't expired (max 6 months)
- Verify your Team ID and Key ID are correct

### "Authorization failed" error
- Make sure you're signed into Apple Music with the browser
- Check that your Apple Music subscription is active
- Try using a different browser

### "Failed to initialize MusicKit" error
- Verify your developer token is properly set in `index.html`
- Check browser console for detailed error messages
- Ensure your MusicKit identifier is properly configured

## What's Next?

Once you've successfully exported your library, you can:

1. **View the JSON file** in the `exports/` directory
2. **Use the data** for YouTube search and download (future feature)
3. **Build playlists** or analyze your music collection

## Security Notes

⚠️ **Important:**
- Never commit your `.env` file or `.p8` key files to version control
- Keep your developer token secure - it provides access to your MusicKit API
- The `.gitignore` file is configured to exclude these sensitive files

## Alternative: Local Music Library Access

If you don't want to pay for Apple Developer membership, you can alternatively:

1. Use iTunes/Music app XML export feature
2. Access local music files directly
3. Use third-party tools to export your library

Let me know if you'd like me to implement one of these alternatives!
