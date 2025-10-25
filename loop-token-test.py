from psnawp_api import PSNAWP
import os, dotenv, time

# This is not really a use case but it seems refresh token can only be used whilst in the same session.
# Doesn't seem to be the case that the refresh token without the NP SSP Cookie can get a new access token.

dotenv.load_dotenv()

# https://ca.account.sony.com/api/v1/ssocookie
npsso_cookie = os.getenv("NPSSO_COOKIE")

# Initialize PSNAWP client (only needed once)
psnawp = PSNAWP(npsso_cookie=npsso_cookie)


# Make an initial request to populate token_response
client = psnawp.me()
my_id = client.online_id
print(f"Online ID: {my_id}")

refresh_token = psnawp.authenticator.token_response["refresh_token"]

# Optionally store refresh_token in Key Vault for backup
# key_vault.store_secret("PSN_REFRESH_TOKEN", refresh_token)

print("Initial refresh token:", refresh_token)

# Example: long-running loop to keep access token alive
while True:
    # Refresh access token using the in-memory refresh token
    psnawp.authenticator.fetch_access_token_from_refresh()
    access_token = psnawp.authenticator.token_response["access_token"]
    print("Refreshed access token:", access_token)
    
    # Wait until next refresh (e.g., 50 min)
    time.sleep(3000)  # 50 min
