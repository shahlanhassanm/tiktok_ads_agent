import sys
from integrations.tiktok_oauth import TikTokOAuthManager
from integrations.tiktok_api import TikTokAdsAPI
from agent.core import AgentCore
from utils.logger import setup_logger

logger = setup_logger()

def main():
    print("🎬 Welcome to TikTok Ads Agent CLI 🎬")
    print("Note: This agent runs locally with mocked APIs for demonstration.")
    
    # 1. OAuth Setup
    oauth = TikTokOAuthManager()
    print(f"\n[1] Please authorize the app: {oauth.get_auth_url()}")
    print("💡 Debug: Enter 'FAIL_SCOPE' or 'FAIL_GEO' to test error handling.")
    
    while True:
        code = input("Enter the Authorization Code from the URL: ").strip()
        try:
            token = oauth.exchange_code_for_token(code)
            print(f"✅ Authentication Successful! Token: {token[:15]}...")
            break
        except Exception as e:
            print(f"❌ Auth Failed: {e}")
            retry = input("Retry? (y/n): ")
            if retry.lower() != 'y':
                sys.exit(0)

    # 2. Initialize Agent
    api = TikTokAdsAPI(token)
    agent = AgentCore(api)

    # 3. Conversation Loop
    print("\n--- 🤖 Agent Initialized ---")
    print("Let's set up your campaign.")
    
    # Initial prompt
    response = agent.run_step("") 
    print(f"\nAgent: {response}")

    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ['exit', 'quit']:
            break
        
        response = agent.run_step(user_input)
        print(f"\nAgent: {response}")
        
        if "Success!" in response or "Submission cancelled" in response:
            break

if __name__ == "__main__":
    main()
