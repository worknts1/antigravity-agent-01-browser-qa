# Agent 01 — Self-Healing Live Browser QA Agent (100% Free Tier)

Part of the **QuantaScale 5 Free Antigravity Agents** collection.

## Why ChatGPT / Claude Web Can't Build This
Web chatbots cannot launch an interactive browser against your `localhost`, click buttons, test `390x844` mobile layouts, inspect live console/network failures, patch your local source code, and re-verify automatically.

## How It Works on Free Antigravity (`Gemini 4 Hydrogen`)
1. Antigravity discovers `.agents/skills/browser-qa/SKILL.md` automatically.
2. Start the target server (`python sample_app/server.py`).
3. Run `/browser` in the Antigravity App on **Gemini 4 Hydrogen**:
   > `Run QA on http://127.0.0.1:8765 using @SKILL.md: test empty submit, valid submit, and 390px mobile layout.`
4. Antigravity's built-in Browser Subagent clicks through the live UI, detects any 4xx/5xx or layout issue, patches code, and verifies `200 OK`.

## Verify Locally
```bash
python -m unittest discover -s tests -v
```
