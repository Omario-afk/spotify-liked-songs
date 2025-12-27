# Spotify Liked Songs Viewer

A beautiful web app to view your Spotify liked songs with album artwork and audio previews.

![Preview](https://img.shields.io/badge/Spotify-1ED760?style=for-the-badge&logo=spotify&logoColor=white)

## Features

- 🎵 View all your liked songs with album artwork
- 🎧 30-second audio previews (where available)
- 🎨 Beautiful dark theme with smooth animations
- 📱 Fully responsive design
- 🔐 Secure OAuth authentication

## Deploy to Vercel

### 1. Create a Spotify App

1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Click "Create App"
3. Fill in:
   - **App name**: My Liked Songs (or anything you want)
   - **App description**: View my liked songs
   - **Redirect URI**: `https://your-vercel-app.vercel.app/api/callback` (update after deploying)
4. Save and note your **Client ID** and **Client Secret**

### 2. Deploy to Vercel

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/YOUR_USERNAME/spotify-liked-songs)

Or deploy manually:

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel
```

### 3. Configure Environment Variables

In your Vercel project settings, add these environment variables:

| Variable | Value |
|----------|-------|
| `SPOTIFY_CLIENT_ID` | Your Spotify app's Client ID |
| `SPOTIFY_CLIENT_SECRET` | Your Spotify app's Client Secret |
| `REDIRECT_URI` | `https://your-app.vercel.app/api/callback` |

### 4. Update Spotify Redirect URI

Go back to your Spotify app settings and update the Redirect URI to match your deployed Vercel URL:

```
https://your-app.vercel.app/api/callback
```

## Local Development

1. Clone the repository
2. Create a `.env` file:

```env
SPOTIFY_CLIENT_ID=your_client_id
SPOTIFY_CLIENT_SECRET=your_client_secret
REDIRECT_URI=http://localhost:3000/api/callback
```

3. Run with Vercel CLI:

```bash
vercel dev
```

4. Add `http://localhost:3000/api/callback` to your Spotify app's Redirect URIs

## Project Structure

```
├── api/
│   ├── login.py         # Initiates Spotify OAuth
│   ├── callback.py      # Handles OAuth callback
│   ├── me.py            # Gets current user info
│   ├── liked-songs.py   # Fetches liked songs
│   └── logout.py        # Clears auth cookies
├── public/
│   └── index.html       # Frontend app
├── vercel.json          # Vercel configuration
└── README.md
```

## Tech Stack

- **Frontend**: Vanilla HTML/CSS/JS
- **Backend**: Python (Vercel Serverless Functions)
- **Auth**: Spotify OAuth 2.0
- **Hosting**: Vercel

## License

MIT
