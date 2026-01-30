from utils.logger import setup_logger

logger = setup_logger()

class Validator:
    @staticmethod
    def validate_campaign(name, objective):
        errors = []
        if len(name) < 3:
            errors.append("Campaign name must be at least 3 characters.")
        
        valid_objectives = ["traffic", "conversions"]
        if objective.lower() not in valid_objectives:
            errors.append(f"Objective must be one of {valid_objectives}.")
            
        return errors

    @staticmethod
    def validate_creative(text, cta):
        errors = []
        if not text or len(text) > 100:
            errors.append("Ad text is required and must be under 100 chars.")
            
        if not cta:
            errors.append("Call to Action (CTA) is required.")
            
        return errors

    @staticmethod
    def validate_music_constraint(objective, has_music):
        # Case C Logic
        if objective.lower() == "conversions" and not has_music:
            return "Music is REQUIRED for Conversion campaigns."
        return None
