import json

def handler(request):
    """Clear auth cookies and logout"""
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json'
        },
        'multiValueHeaders': {
            'Set-Cookie': [
                'spotify_access_token=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0',
                'spotify_refresh_token=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0'
            ]
        },
        'body': json.dumps({'success': True})
    }
