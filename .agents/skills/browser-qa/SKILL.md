---
name: browser-qa
description: Self-healing live Browser QA playbook for localhost web apps using Antigravity's built-in /browser subagent on Free Gemini 4 Hydrogen.
---

# Self-Healing Live Browser QA Agent

1. Launch the target local dev server (e.g. `http://localhost:8765` or `http://localhost:3000`).
2. Invoke `/browser` to open the live page at desktop (`1280x800`) and mobile (`390x844`) viewports.
3. Click primary buttons, submit forms with valid & invalid inputs, and check for console errors or failed HTTP requests (`>= 400`).
4. If any error or layout overflow occurs, inspect the exact source file, apply the minimal root-cause fix, and re-run `/browser` verification until `200 OK` with zero console errors.
