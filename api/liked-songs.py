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
    """Fetch user's liked songs"""
    access_token = get_cookie(request, 'spotify_access_token')
    
    if not access_token:
        return {
            'statusCode': 401,
            'headers': {
                'Content-Type': 'application/json'
            },
            'body': json.dumps({'error': 'Not authenticated'})
        }
    
    # Check for pagination URL
    query_params = request.get('queryStringParameters') or {}
    custom_url = query_params.get('url')
    
    if custom_url:
        api_url = custom_url
    else:
        api_url = 'https://api.spotify.com/v1/me/tracks?limit=50'
    
    req = urllib.request.Request(
        api_url,
        headers={
            'Authorization': f'Bearer {access_token}'
        }
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json'
                },
                'body': json.dumps(data)
            }
    except urllib.error.HTTPError as e:
        if e.code == 401:
            return {
                'statusCode': 401,
                'headers': {
                    'Content-Type': 'application/json'
                },
                'body': json.dumps({'error': 'Token expired'})
            }
        return {
            'statusCode': e.code,
            'headers': {
                'Content-Type': 'application/json'
            },
            'body': json.dumps({'error': str(e)})
        }
