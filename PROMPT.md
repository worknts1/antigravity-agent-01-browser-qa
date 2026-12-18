# Ready-to-Copy Prompts for Viewers (Free Tier: Gemini 4 Hydrogen)

## 1. Install in Any Project (10 Seconds)
Copy the `.agents` folder from this repo into your own web project root:
```bash
cp -r .agents /path/to/your-web-project/
```

---

## 2. Copy-Paste Prompt — For Your Own Website (`localhost:3000`)
Open your project in Antigravity, select **Gemini 4 Hydrogen**, and paste:

```text
/browser Follow @.agents/skills/browser-qa/SKILL.md and run a full live QA pass on http://localhost:3000.
Test desktop (1280x800) and mobile (390x844), try invalid and valid form inputs, check console errors and failed network requests, fix any bug you find in my code, and re-verify until everything passes.
```

---

## 3. Copy-Paste Prompt — Try the Included Demo App First
Start the demo server (`python sample_app/server.py`) and paste:

```text
/browser Follow @.agents/skills/browser-qa/SKILL.md on http://127.0.0.1:8765.
Test submitting an empty note, submitting a valid note, and checking the 390x844 mobile viewport. Report all network status codes and screenshots.
```
