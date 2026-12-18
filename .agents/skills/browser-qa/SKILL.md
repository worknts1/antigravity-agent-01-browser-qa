---
name: browser-qa
description: Universal self-healing live Browser QA skill for any localhost web app (Next.js, Vite, React, Flask, FastAPI) using Antigravity /browser on Free Gemini 4 Hydrogen.
---

# Universal Self-Healing Live Browser QA Agent

Drop this `.agents/` folder into **any** web project. Whenever you run `/browser` QA:

## 1. Launch & Baseline
- Start or reuse the target local dev server (e.g. `http://localhost:3000` or `http://127.0.0.1:8765`).
- Open the page in Antigravity's built-in Browser Subagent across BOTH viewports:
  - **Desktop:** `1280x800`
  - **Mobile:** `390x844`

## 2. Automated Functional & Layout Checks
1. **Console & Runtime Errors:** Record any `console.error` or uncaught `pageerror`. Zero allowed.
2. **Network Health:** Flag any XHR/fetch returning HTTP `>= 400` during normal valid user flows.
3. **Interactive Flows:**
   - Test **empty / invalid form submission** (verify clean inline validation message, no crash).
   - Test **valid form submission / primary CTA click** (verify UI updates and persists across reload if backed by API/DB).
4. **Layout & Asset Integrity (Desktop + Mobile):**
   - Verify `document.documentElement.scrollWidth <= window.innerWidth` (no horizontal overflow on mobile `390px`).
   - Verify every visible `<img>` has `complete && naturalWidth > 0`.

## 3. Self-Healing Fix Loop (Max 3 Cycles)
- For any failure found:
  1. Locate the exact component, CSS rule, or API route causing the bug.
  2. Apply the minimal, clean fix (do not change unrelated files).
  3. Re-test the failing flow on **both** `1280x800` and `390x844` in `/browser`.
  4. Only report **PASS** once all checks pass with zero console errors and zero horizontal overflow.
