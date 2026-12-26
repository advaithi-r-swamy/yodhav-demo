# Yodhav · Smart Dual-Mode Safety System (demo site)

Interactive concept site for the YIP innovation project. It simulates the Yodhav Android app:
a hands-free emergency trigger (4 shakes or 5 power presses), a silent 10-second guard, an SMS with a
Maps link to Guardian 1, and escalation to Guardian 2 after 90 seconds without a reply.
Guardian Mode shows what the other phone does: three strong vibrations, an optional loud alarm
(up to 1 minute, stopped by opening the screen), a one-tap "I'm responding" reply, and one soft vibration
on the sender's phone. Test alerts are marked TEST and never ring the alarm.
The anonymous Reporting Mode was dropped from the final version; `views/reporting.py` is kept for reference only and is not shown.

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
- `views/` — one module per page (overview, emergency, guardian, safety, pilot; reporting is unused)
- `Yodhav_Demo_Video_VO.mp4` — narrated, cartoon-style demo video shown on the Overview page (about 11 MB, 4 minutes; updated with the corrected 2024 and 2025 figures)
- `.streamlit/config.toml` — dark theme (must stay at the repo root)
- `Yodhav_Story_Video.mp4` — 77-second cartoon story (Asha and Meera) shown in the first tab of the video section on the Overview page (about 6 MB)
