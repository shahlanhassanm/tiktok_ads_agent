from agent.state_manager import StateManager
from agent.validator import Validator
from agent.llm_engine import MockLLMEngine
from integrations.tiktok_api import TikTokAdsAPI
from utils.logger import setup_logger

logger = setup_logger()

class AgentCore:
    def __init__(self, api_client):
        self.state = StateManager()
        self.llm = MockLLMEngine(self.state)
        self.validator = Validator()
        self.api = api_client

    def run_step(self, user_input):
        """
        Main logic loop:
        1. Parse Input (LLM)
        2. Validate Data
        3. Update State
        4. Decide Next System Message
        """
        
        # 1. Parse Input
        parsed = self.llm.process(user_input, self.state.step)
        data = parsed["extracted_data"]
        
        # 2. Update State & Validate
        response_msg = ""
        
        if self.state.step == "CAMPAIGN_DETAILS":
            if "campaign_name" in data:
                self.state.update("campaign_name", data["campaign_name"])
            if "objective" in data:
                # Validation for objective happens here
                err = self.validator.validate_campaign("valid_name", data["objective"]) # temp name check
                if any("Objective" in e for e in err):
                     return f"❌ Invalid Objective. {err[0]} Please try again."
                self.state.update("objective", data["objective"])

            if not self.state.data["campaign_name"]:
                return "What is your **Campaign Name**?"
            if not self.state.data["objective"]:
                return f"Campaign '{self.state.data['campaign_name']}' set. Is this for **Traffic** or **Conversions**?"
            
            # Transition
            self.state.step = "CREATIVE"
            return f"Great! defined '{self.state.data['campaign_name']}' ({self.state.data['objective']}).\nNow, provide your **Ad Text** and **CTA** (e.g., 'Buy Now')."

        elif self.state.step == "CREATIVE":
            if "ad_text" in data:
                self.state.update("ad_text", data["ad_text"])
            if "cta" in data:
                self.state.update("cta", data["cta"])

            if not self.state.data["ad_text"]:
                return "Please provide the **Ad Text**."
            if not self.state.data["cta"]:
                return "Please provide a **Call to Action** (CTA)."
            
            # Transition
            self.state.step = "MUSIC"
            return "Creative set. Now, how about Music?\nOptions: \n1. Enter **Music ID**\n2. Type **'Upload'** for custom\n3. Type **'No Music'**"

        elif self.state.step == "MUSIC":
            # Logic for Music
            mode = data.get("music_mode")
            music_id = data.get("music_id")

            if mode == "none":
                # Validate Constraint (Case C)
                err = self.validator.validate_music_constraint(self.state.data["objective"], False)
                if err:
                    return f"❌ Rule Violation: {err}\nPlease provide a Music ID or upload custom music."
                self.state.update("music_mode", "none")
                self.state.step = "REVIEW"
                return self.finalize_campaign()

            if mode == "custom":
                # Case B: Simulate Upload
                self.state.update("music_mode", "custom")
                # Ask for file path simulation
                if "file_path" not in data: # Simple flow assume we proceed to ask
                     # For specific automation simplicity, trigger upload immediately if 'upload' was said
                     res = self.api.upload_custom_music("demo_song.mp3")
                     if res["success"]:
                         self.state.update("music_id", res["curated_music_id"])
                         self.state.step = "REVIEW"
                         return f"✅ Custom music uploaded! ID: {res['curated_music_id']}.\n" + self.finalize_campaign()
                     else:
                         return f"❌ Upload failed: {res['error']}"

            if music_id:
                # Case A: Validate ID
                res = self.api.validate_music_id(music_id)
                if not res["valid"]:
                    return f"❌ Music Validation Failed: {res['reason']}\nPlease try another ID or upload."
                
                self.state.update("music_id", music_id)
                self.state.update("music_mode", "existing")
                self.state.step = "REVIEW"
                return f"✅ Music verified: {res['metadata']['title']}.\n" + self.finalize_campaign()
            
            return "Please provide a valid Music ID, say 'Upload', or 'No Music'."

        elif self.state.step == "REVIEW":
             if "yes" in user_input.lower():
                 return self.submit_campaign()
             return "Submission cancelled."

        return "I didn't understand. Please check the options."

    def finalize_campaign(self):
        summary = self.state.get_summary()
        return f"""
✨ **Campaign Review** ✨
- Name: {summary['campaign_name']}
- Objective: {summary['objective']}
- Text: {summary['ad_text']}
- CTA: {summary['cta']}
- Music: {summary['music_id'] or 'None'}

Type **'Yes'** to submit to TikTok Ads.
"""

    def submit_campaign(self):
        try:
            res = self.api.create_ad(self.state.get_summary())
            return f"🚀 **Success!** Campaign submitted. Ad ID: {res['ad_id']} (Status: {res['status']})"
        except Exception as e:
            return f"⚠️ **Submission Failed**\nReason: {str(e)}\nSuggestion: Check your permissions or campaign settings."
