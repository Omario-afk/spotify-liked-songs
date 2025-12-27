import os
from http.cookies import SimpleCookie
import urllib.parse

def handler(request):
    """Redirect to Spotify authorization"""
    client_id = os.environ.get('SPOTIFY_CLIENT_ID')
    redirect_uri = os.environ.get('REDIRECT_URI', 'https://your-app.vercel.app/api/callback')
    
    if not client_id:
        return {
            'statusCode': 500,
            'body': 'SPOTIFY_CLIENT_ID not configured'
        }
    
    scope = 'user-library-read'
    
    params = urllib.parse.urlencode({
        'client_id': client_id,
        'response_type': 'code',
        'redirect_uri': redirect_uri,
        'scope': scope,
        'show_dialog': 'true'
    })
    
    auth_url = f'https://accounts.spotify.com/authorize?{params}'
    
    return {
        'statusCode': 302,
        'headers': {
            'Location': auth_url
        }
    }
