import json
import re

class MockLLMEngine:
    """
    Simulates an LLM for the purpose of this assignment to avoid dependencies on external API keys.
    It parses user input using regex/logic and returns the structured JSON format defined in prompts.
    In a real scenario, this would be a wrapper around openai.ChatCompletion.
    """
    def __init__(self, state_manager):
        self.state = state_manager

    def process(self, user_input, current_step):
        user_input = user_input.strip()
        response = {
            "reasoning": "",
            "extracted_data": {},
            "next_action": "continue", # continue, finish, error
            "message": ""
        }

        # --- Step: Campaign Details ---
        if current_step == "CAMPAIGN_DETAILS":
            # Heuristic: Look for "name is X" or just "X" if we asked for name
            # For simplicity, we assume the user answers reasonably directly.
            
            # Check for generic "set name to X" pattern
            name_match = re.search(r"(?:name|campaign) is (.+)", user_input, re.IGNORECASE)
            if name_match:
                response["extracted_data"]["campaign_name"] = name_match.group(1).strip()
            
            # Check for objective
            if "traffic" in user_input.lower():
                response["extracted_data"]["objective"] = "Traffic"
            elif "conversion" in user_input.lower():
                response["extracted_data"]["objective"] = "Conversions"
            
            # If plain input and we need name
            if not response["extracted_data"] and not self.state.data["campaign_name"]:
                 response["extracted_data"]["campaign_name"] = user_input

        # --- Step: Creative ---
        elif current_step == "CREATIVE":
            # Check for ad text
            if "text:" in user_input.lower():
                 parts = user_input.split("text:", 1)
                 response["extracted_data"]["ad_text"] = parts[1].split("cta:", 1)[0].strip()
            
            # Check for CTA
            if "cta:" in user_input.lower():
                 parts = user_input.split("cta:", 1)
                 response["extracted_data"]["cta"] = parts[1].strip()

            # Fallback simple parsing if user just types text
            if not response["extracted_data"]:
                if not self.state.data["ad_text"]:
                    response["extracted_data"]["ad_text"] = user_input
                elif not self.state.data["cta"]:
                    response["extracted_data"]["cta"] = user_input

        # --- Step: Music ---
        elif current_step == "MUSIC":
            if "no music" in user_input.lower() or "none" in user_input.lower():
                 response["extracted_data"]["music_mode"] = "none"
            elif "upload" in user_input.lower() or "custom" in user_input.lower():
                 response["extracted_data"]["music_mode"] = "custom"
            elif "id" in user_input.lower() or user_input.isdigit() or "music_" in user_input:
                 # Extract ID
                 id_match = re.search(r"(?:id|music)\s?[:=]?\s?([a-zA-Z0-9_]+)", user_input, re.IGNORECASE)
                 if id_match:
                      response["extracted_data"]["music_id"] = id_match.group(1)
                 else:
                      response["extracted_data"]["music_id"] = user_input # Assume direct ID input

        response["reasoning"] = f"Parsed input '{user_input}' based on step {current_step}."
        return response
