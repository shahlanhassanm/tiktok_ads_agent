from integrations.tiktok_oauth import TikTokOAuthManager
from integrations.tiktok_api import TikTokAdsAPI
from agent.core import AgentCore

def run_scenario(name, inputs, expected_keywords):
    print(f"\n🔹 Running Scenario: {name}")
    
    # Setup
    oauth = TikTokOAuthManager()
    token = oauth.exchange_code_for_token("valid_code")
    api = TikTokAdsAPI(token)
    agent = AgentCore(api)
    
    # Initial
    print(f"Agent: {agent.run_step('')}")
    
    for inp in inputs:
        print(f"User: {inp}")
        resp = agent.run_step(inp)
        print(f"Agent: {resp}")
        
    # Check result
    if any(k in resp for k in expected_keywords):
        print(f"✅ Scenario '{name}' PASSED")
    else:
        print(f"❌ Scenario '{name}' FAILED. Expected one of {expected_keywords}")

if __name__ == "__main__":
    # 1. Happy Path Traffic No Music
    run_scenario(
        "Traffic - No Music (Allowed)",
        [
            "My Campaign",
            "Traffic",
            "This is ad text",
            "Shop Now",
            "No Music",
            "Yes" # Submit
        ],
        ["Success!", "ad_"]
    )

    # 2. Conversion No Music (Blocked) -> Fix
    run_scenario(
        "Conversion - No Music (Blocked)",
        [
            "Conv Campaign",
            "Conversions",
            "Buy Stuff",
            "Buy Now",
            "No Music", # Should fail
            "upload",   # Fix
            "Yes"
        ],
        ["Success!", "ad_"]
    )

    # 3. API Failure Handling
    run_scenario(
        "Geo Restriction Failure",
        [
            "FAIL_GEO Campaign", # Trigger trigger
            "Traffic",
            "text",
            "cta",
            "No Music",
            "Yes"
        ],
        ["Submission Failed", "Geo-restriction"]
    )
