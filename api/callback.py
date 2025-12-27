import os
import json
import urllib.request
import urllib.parse

def handler(request):
    """Handle Spotify OAuth callback"""
    # Parse query parameters
    query = urllib.parse.parse_qs(request.get('queryStringParameters', '') or '')
    
    # Handle as dict if already parsed
    if isinstance(request.get('queryStringParameters'), dict):
        query = {k: [v] if not isinstance(v, list) else v for k, v in request.get('queryStringParameters', {}).items()}
    
    code = query.get('code', [None])[0]
    error = query.get('error', [None])[0]
    
    if error:
        return {
            'statusCode': 302,
            'headers': {
                'Location': f'/?error={error}'
            }
        }
    
    if not code:
        return {
            'statusCode': 302,
            'headers': {
                'Location': '/?error=No authorization code received'
            }
        }
    
    client_id = os.environ.get('SPOTIFY_CLIENT_ID')
    client_secret = os.environ.get('SPOTIFY_CLIENT_SECRET')
    redirect_uri = os.environ.get('REDIRECT_URI', 'https://your-app.vercel.app/api/callback')
    
    # Exchange code for tokens
    token_data = urllib.parse.urlencode({
        'grant_type': 'authorization_code',
        'code': code,
        'redirect_uri': redirect_uri
    }).encode()
    
    # Create auth header
    import base64
    auth_header = base64.b64encode(f'{client_id}:{client_secret}'.encode()).decode()
    
    req = urllib.request.Request(
        'https://accounts.spotify.com/api/token',
        data=token_data,
        headers={
            'Authorization': f'Basic {auth_header}',
            'Content-Type': 'application/x-www-form-urlencoded'
        }
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            tokens = json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        error_body = e.read().decode()
        return {
            'statusCode': 302,
            'headers': {
                'Location': f'/?error=Token exchange failed: {error_body}'
            }
        }
    
    access_token = tokens.get('access_token')
    refresh_token = tokens.get('refresh_token')
    expires_in = tokens.get('expires_in', 3600)
    
    # Set cookies and redirect
    return {
        'statusCode': 302,
        'headers': {
            'Location': '/',
            'Set-Cookie': f'spotify_access_token={access_token}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age={expires_in}'
        },
        'multiValueHeaders': {
            'Set-Cookie': [
                f'spotify_access_token={access_token}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age={expires_in}',
                f'spotify_refresh_token={refresh_token}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=31536000'
            ]
        }
    }
