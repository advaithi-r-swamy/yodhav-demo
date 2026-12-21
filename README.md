# Yodhav · Smart Dual-Mode Safety System (demo site)

Interactive concept site for the YIP innovation project. It simulates the Yodhav Android app:
a hands-free emergency trigger (4 shakes or 5 power presses), a silent 10-second guard, an SMS with a
Maps link to Guardian 1, and escalation to Guardian 2 after 90 seconds without a reply.
Reporting Mode is a design preview for a planned second phase.

**No real alerts or reports are sent from this site.** In a real emergency, call 112.

## Run locally

```
pip install -r requirements.txt
streamlit run app.py
```

Needs Python 3.12 and Streamlit 1.68 or newer (older versions fail on `width="stretch"`).

## Deploy on Streamlit Community Cloud

1. Push this folder to a GitHub repository, with `app.py` at the top level.
2. At share.streamlit.io choose "New app", pick the repo and branch, and set the main file to `app.py`.
3. In advanced settings choose Python 3.12, then Deploy.

Free apps sleep after a few days without visitors: open the link before a presentation to wake it.

## Layout

- `app.py` — entry point and page routing
- `ui.py`, `styles.py` — shared layout, design system and CSS
- `views/` — one module per page (overview, emergency, guardian, reporting, safety, pilot)
- `Yodhav_Demo_Video_VO.mp4` — narrated demo video shown on the Overview page (about 8.6 MB)
- `.streamlit/config.toml` — dark theme (must stay at the repo root)
