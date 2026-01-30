import time
from utils.logger import setup_logger

logger = setup_logger()

class TikTokOAuthManager:
    """
    Simulates TikTok OAuth flow.
    """
    def __init__(self):
        self.auth_url = "https://ads.tiktok.com/marketing_api/auth?app_id=12345&redirect_uri=http://localhost:8080"
        self.access_token = None

    def get_auth_url(self):
        return self.auth_url

    def exchange_code_for_token(self, code):
        """
        Simulates exchanging an auth code for a token.
        Supports 'magic codes' to trigger errors for demonstration.
        """
        logger.info(f"Connecting to TikTok OAuth to exchange code: {code}")
        time.sleep(1.5)  # Simulate network latency

        if code == "FAIL_SCOPE":
            raise ValueError("Error: Missing required scope 'ads.management'. Please re-authorize with correct permissions.")
        
        if code == "FAIL_GEO":
            raise ValueError("Error: 403 Forbidden. Your account is geo-restricted and cannot access this API from the current region.")
        
        if code == "FAIL_REVOKED":
            raise ValueError("Error: Authorization code expired or revoked. Please restart the flow.")

        # Happy path
        self.access_token = f"tok_{int(time.time())}_valid_access_token"
        return self.access_token

    def get_token(self):
        return self.access_token
