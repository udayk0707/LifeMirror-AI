# LifeMirror AI | 24-hour Hackathon MVP

A polished, offline-first Streamlit prototype with registration/login, bcrypt password hashing, separate user diaries, 45 days of **fictional** seeded demo memories, a journal, memory timeline, keyword-based "Ask My Past", and reminder preferences.

## Run it (Windows PowerShell)
1. Extract the ZIP and open the `LifeMirrorAI` folder in VS Code.
2. Open Terminal > New Terminal.
3. `py -m venv .venv`
4. `.\.venv\Scripts\Activate.ps1`
5. `python -m pip install -r requirements.txt`
6. `python seed_demo.py`
7. `python -m streamlit run app.py`
8. Open `http://localhost:8501` if your browser doesn't open automatically.

Demo login: `demo@lifemirror.local` / `Demo@12345`

For macOS/Linux, replace steps 3-4 with `python3 -m venv .venv` and `source .venv/bin/activate`.

## What works
- Register/login/logout with per-user SQL queries and bcrypt password hashing
- Create, browse, search, delete diary entries
- Ask My Past retrieves relevant entries using keyword overlap, with original dates and text
- Fictional 45-day seed dataset, safe to rerun without duplicates
- Save preferred reminder time (notifications not implemented)

## Honest limitations
- **No Gemini or other generative AI is connected**. The "Ask My Past" feature is a local keyword retrieval demo, not AI advice.
- No microphone capture, email verification, password reset, or background reminder delivery.
- This is a local prototype, **not production-secure**. No HTTPS, rate limiting, encrypted database, robust session infrastructure, or multi-tenant production hardening. Use fictional data only.
- Demo account credentials are intentionally public and must never be used for personal entries.
- Do not publish the SQLite database or commit real diary entries to Git.

## Next upgrade
Add Gemini-powered retrieval-augmented reflection after verifying user-specific memory retrieval, plus secure hosted auth and database before accepting real personal data.
