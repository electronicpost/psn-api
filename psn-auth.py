from psnawp_api import PSNAWP
import os, dotenv

dotenv.load_dotenv()

# https://ca.account.sony.com/api/v1/ssocookie
npsso_cookie = os.getenv("NPSSO_COOKIE")

# Initialize PSNAWP client
psnawp = PSNAWP(npsso_cookie=npsso_cookie)

client = psnawp.me()
my_id = client.online_id
print(f"Online ID: {my_id}")

access_token = psnawp.authenticator.token_response["access_token"]
refresh_token = psnawp.authenticator.token_response["refresh_token"]

print("Access token:", access_token)
print("Refresh token:", refresh_token)

# Save refresh token for later
with open("refresh_token.txt", "w") as f:
    f.write(refresh_token)

# PSNAWP uses lazy authentication, so token_response isn’t populated until you make a request—like psnawp.me().

# Trying to access the token immediately after initializing the client will return None.
