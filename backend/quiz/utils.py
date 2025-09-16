import jwt
import time
from datetime import datetime, timedelta
from django.conf import settings
from google.auth.transport import requests
from google.oauth2 import id_token


def generate_jwt_tokens(user):
    """Generate access and refresh JWT tokens for a user."""
    now = datetime.utcnow()

    # Access token
    access_payload = {
        'user_id': user.id,
        'email': user.email,
        'exp': now + timedelta(seconds=settings.JWT_ACCESS_TOKEN_LIFETIME),
        'iat': now,
        'type': 'access'
    }

    # Refresh token
    refresh_payload = {
        'user_id': user.id,
        'exp': now + timedelta(seconds=settings.JWT_REFRESH_TOKEN_LIFETIME),
        'iat': now,
        'type': 'refresh'
    }

    access_token = jwt.encode(access_payload, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    refresh_token = jwt.encode(refresh_payload, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)

    return access_token, refresh_token


def verify_google_token(id_token_string):
    """Verify Google ID token and return user info."""
    try:
        # Verify the token
        idinfo = id_token.verify_oauth2_token(
            id_token_string,
            requests.Request(),
            settings.GOOGLE_OAUTH2_CLIENT_ID
        )

        # Check issuer
        if idinfo['iss'] not in ['accounts.google.com', 'https://accounts.google.com']:
            raise ValueError('Invalid issuer')

        return {
            'google_sub': idinfo['sub'],
            'email': idinfo['email'],
            'display_name': idinfo.get('name', ''),
            'photo_url': idinfo.get('picture', ''),
            'email_verified': idinfo.get('email_verified', False)
        }

    except ValueError as e:
        raise ValueError(f'Invalid Google token: {str(e)}')