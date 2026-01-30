# TikTok Ads AI Agent

A CLI-based AI agent that helps users create TikTok Ad configurations with built-in business rule validation, OAuth simulation, and error reasoning.

## Features

- **Conversational Interface**: Step-by-step guidance.
- **Rules Engine**: Enforces Music constraints (Traffic vs Conversions).
- **Mocked Integration**: Simulates OAuth and API calls.
- **Failure Reasoning**: Explains errors (e.g., Geo-restriction, Permissions) and suggests fixes.

## Setup & Run

1. **Prerequisites**: Python 3.8+
2. **Installation**:
   ```bash
   # No external dependencies required for the base agent
   ```
3. **Run the Agent**:
   ```bash
   python tiktok_ads_agent/main.py
   ```

## Architecture

- `agent/core.py`: Main controller.
- `agent/llm_engine.py`: Simulates LLM structured extraction (Rule-based).
- `agent/validator.py`: Business logic.
- `integrations/`: Mocked API modules.

## Testing Verification

Run the automated verification script:
```bash
python tiktok_ads_agent/verify_agent.py
```
