# Agent 01 — Self-Healing Live Browser QA Agent (100% Free Tier)

Part of the **QuantaScale 5 Free Antigravity Agents** toolkit.

## Why ChatGPT / Claude Web Can't Build This
Web chatbots cannot launch a real browser against your `localhost`, test desktop (`1280x800`) + mobile (`390x844`) layouts, catch failed `fetch` / console errors, patch your local code, and re-verify automatically.

## Use It on ANY Project in 2 Steps
1. Copy `.agents/skills/browser-qa/SKILL.md` into your Next.js, React, Vite, or Python web project.
2. Paste the ready-made prompt from [`PROMPT.md`](./PROMPT.md) into Antigravity (**Gemini 4 Hydrogen** Free Tier):
   ```text
   /browser Follow @.agents/skills/browser-qa/SKILL.md and run a full live QA pass on http://localhost:3000.
   ```

## Try Included Sample App & Tests
```bash
python -m unittest discover -s tests -v
python sample_app/server.py
```
