"""
Generate Apple Music Developer Token (JWT)

This script generates a developer token for the Apple Music API.
The token is valid for 6 months from the date of creation.
"""

import jwt
import datetime
import os
from dotenv import load_dotenv

load_dotenv()


def generate_developer_token():
    """Generate an Apple Music developer token"""

    # Load credentials from environment
    team_id = os.getenv('APPLE_TEAM_ID')
    key_id = os.getenv('APPLE_KEY_ID')
    key_path = os.getenv('APPLE_PRIVATE_KEY_PATH')

    if not all([team_id, key_id, key_path]):
        print("Error: Missing credentials in .env file")
        print("Please ensure APPLE_TEAM_ID, APPLE_KEY_ID, and APPLE_PRIVATE_KEY_PATH are set")
        return None

    if not os.path.exists(key_path):
        print(f"Error: Private key file not found at {key_path}")
        return None

    try:
        # Read the private key
        with open(key_path, 'r') as f:
            private_key = f.read()

        # Token expires in 6 months (max allowed by Apple)
        expiration_time = datetime.datetime.now() + datetime.timedelta(days=180)

        # Create the token headers
        headers = {
            'alg': 'ES256',
            'kid': key_id
        }

        # Create the token payload
        payload = {
            'iss': team_id,  # Issuer (Team ID)
            'iat': int(datetime.datetime.now().timestamp()),  # Issued at
            'exp': int(expiration_time.timestamp())  # Expiration time
        }

        # Generate the token
        token = jwt.encode(payload, private_key, algorithm='ES256', headers=headers)

        print("Developer token generated successfully!")
        print(f"\nExpires: {expiration_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"\nToken:\n{token}")
        print("\nCopy this token and paste it in templates/index.html")
        print("   Replace 'YOUR_DEVELOPER_TOKEN_HERE' with the token above")

        # Optionally save to a file
        with open('developer_token.txt', 'w') as f:
            f.write(token)
        print("\nToken also saved to: developer_token.txt")

        return token

    except Exception as e:
        print(f"Error generating token: {e}")
        return None


if __name__ == '__main__':
    print("Apple Music Developer Token Generator\n")
    generate_developer_token()
