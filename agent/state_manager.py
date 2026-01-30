class StateManager:
    def __init__(self):
        self.data = {
            "campaign_name": None,
            "objective": None,
            "ad_text": None,
            "cta": None,
            "music_mode": None, # 'existing', 'custom', 'none'
            "music_id": None
        }
        self.step = "CAMPAIGN_DETAILS" # CAMPAIGN_DETAILS, CREATIVE, MUSIC, REPORT

    def update(self, key, value):
        if key in self.data:
            self.data[key] = value

    def is_campaign_complete(self):
        return self.data["campaign_name"] and self.data["objective"]

    def is_creative_complete(self):
        return self.data["ad_text"] and self.data["cta"]
    
    def get_summary(self):
        return self.data
