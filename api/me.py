import os
import json
import urllib.request
import urllib.parse
from http.cookies import SimpleCookie

def get_cookie(request, name):
    """Extract cookie value from request"""
    cookie_header = request.get('headers', {}).get('cookie', '')
    if not cookie_header:
        cookie_header = request.get('headers', {}).get('Cookie', '')
    
    cookies = SimpleCookie()
    cookies.load(cookie_header)
    
    if name in cookies:
        return cookies[name].value
    return None

def handler(request):
    """Get current user profile"""
    access_token = get_cookie(request, 'spotify_access_token')
    
    if not access_token:
        return {
            'statusCode': 401,
            'body': json.dumps({'error': 'Not authenticated'})
        }
    
    req = urllib.request.Request(
        'https://api.spotify.com/v1/me',
        headers={
            'Authorization': f'Bearer {access_token}'
        }
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            user_data = json.loads(response.read().decode())
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json'
                },
                'body': json.dumps(user_data)
            }
    except urllib.error.HTTPError as e:
        if e.code == 401:
            return {
                'statusCode': 401,
                'body': json.dumps({'error': 'Token expired'})
            }
        return {
            'statusCode': e.code,
            'body': json.dumps({'error': str(e)})
        }
