from integrations.tiktok_oauth import TikTokOAuthManager
from integrations.tiktok_api import TikTokAdsAPI
from agent.core import AgentCore

def test_cta_parsing_bug():
    print(f"\n🔹 Running Scenario: Bug Repro - CTA Logic")
    
    # Setup
    oauth = TikTokOAuthManager()
    token = "mock_token"
    api = TikTokAdsAPI(token)
    agent = AgentCore(api)
    
    # Pre-fill campaign details to jump to Creative step
    agent.state.step = "CAMPAIGN_DETAILS"
    agent.run_step("My Campaign")
    agent.run_step("Traffic")
    
    # Now in Creative Step
    print("Step 1 (Ad Text): 'Buy cool stuff'")
    resp1 = agent.run_step("Buy cool stuff")
    print(f"Agent: {resp1}")
    
    # Now expecting CTA. Before fix, this would fail loop.
    print("Step 2 (CTA): 'Shop Now'")
    resp2 = agent.run_step("Shop Now")
    print(f"Agent: {resp2}")

    if "how about Music" in resp2:
        print("✅ PASS: Successfully moved to Music step.")
    else:
        print("❌ FAIL: Stuck in loop requesting CTA.")

if __name__ == "__main__":
    test_cta_parsing_bug()
