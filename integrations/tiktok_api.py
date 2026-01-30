import time
from utils.logger import setup_logger

logger = setup_logger()

class TikTokAdsAPI:
    """
    Simulates calls to TikTok Marketing API.
    """
    def __init__(self, token):
        self.token = token

    def validate_music_id(self, music_id):
        """
        Validates if a music ID exists and is usable.
        """
        if not self.token:
            raise PermissionError("No access token provided.")
        
        logger.info(f"API: Validating Music ID {music_id}...")
        time.sleep(1)

        if music_id == "INVALID_ID":
            return {"valid": False, "reason": "Music ID not found in library."}
        
        if music_id == "RESTRICTED_ID":
             return {"valid": False, "reason": "Music ID is rights-restricted in the target region."}

        return {"valid": True, "metadata": {"title": "Viral Song 2024", "artist": "TikTok Star"}}

    def upload_custom_music(self, file_path):
        """
        Simulates music upload.
        """
        logger.info(f"API: Uploading file {file_path}...")
        time.sleep(2)
        
        if "fail" in file_path.lower():
             return {"success": False, "error": "File format not supported. Use MP3/WAV."}

        # Return a mock ID
        return {"success": True, "curated_music_id": f"music_custom_{int(time.time())}"}

    def create_ad(self, campaign_data):
        """
        Simulates ad creation submission.
        """
        logger.info("API: Submitting Ad Configuration...")
        time.sleep(1.5)

        # Trigger failures based on content for demo purposes
        if "FAIL_PERM" in campaign_data.get('campaign_name', ''):
             raise PermissionError("API Error: Account lacks 'ads_management' permission.")
        
        if "FAIL_GEO" in campaign_data.get('campaign_name', ''):
            raise ConnectionError("API Error: 403 Geo-restriction from TikTok API.")

        return {"success": True, "ad_id": f"ad_{int(time.time())}", "status": "IN_REVIEW"}
