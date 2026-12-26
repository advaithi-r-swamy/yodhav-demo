"""Mode 01 — interactive simulation of the silent emergency alert."""

import datetime as dt
import html as html_lib
import math
import time

import streamlit as st

import ui

COUNTDOWN_SECONDS = 10

TRIGGERS = [
    "Shake the phone hard 4 times",
    "Press the power button 5 times",
]

TRIGGER_CAPTIONS = [
    "Phone stays locked in a pocket or bag. The motion sensor counts 4 hard shakes in quick succession.",
    "Screen on/off events are counted: 5 presses within 5 seconds. No unlock, no app, no typing.",
]

NETWORKS = [
    "Normal · SMS goes through",
    "Weak signal · first SMS fails",
    "No service or no balance",
]

REPLIES = [
    "Guardian 1 replies “YODHAV ACK”",
    "Nobody replies",
]

DEMO_LAT, DEMO_LNG = 9.5916, 76.5222  # the same demo point the Android app uses
ALERT_SMS = (
    f"YODHAV ALERT! I need help. Map: https://maps.google.com/?q={DEMO_LAT},{DEMO_LNG} (HH:mm)"
)


# --------------------------------------------------------------------------- state


# Streamlit forgets a widget's value when its page is not drawn. These settings are
# copied to "_keep_*" keys (which are not widgets) and restored when the page is reopened.
_DEFAULTS = {
    "em_armed": False,
    "em_trigger": TRIGGERS[0],
    "em_net": NETWORKS[0],
    "em_reply": REPLIES[0],
}


def _init_state() -> None:
    st.session_state.setdefault("phase", "idle")
    st.session_state.setdefault("alert", None)
    for key, default in _DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = st.session_state.get(f"_keep_{key}", default)


def _remember_settings() -> None:
    for key in _DEFAULTS:
        if key in st.session_state:
            st.session_state[f"_keep_{key}"] = st.session_state[key]


def start_alert() -> None:
    if not st.session_state.get("em_armed"):
        st.session_state["em_hint"] = "Arm Emergency Mode first."
        return
    if st.session_state.get("phase") != "idle":
        return
    st.session_state["phase"] = "countdown"
    st.session_state["countdown_start"] = time.time()
    st.session_state["alert"] = None
    st.session_state["em_hint"] = ""


def cancel_alert() -> None:
    st.session_state["phase"] = "cancelled"
    st.session_state["alert"] = None
    st.session_state["em_hint"] = ""


def reset_simulation() -> None:
    st.session_state["phase"] = "idle"
    st.session_state["alert"] = None
    st.session_state["em_hint"] = ""


def _timeline(network: str, reply: str) -> list[tuple[str, str]]:
    """Events after the trigger, following the Android app's EmergencyService."""
    acked = reply == REPLIES[0]
    rows = [
        ("0 s", "Trigger detected with the screen locked. One short vibration; guard starts."),
        ("0–10 s", "Lock-screen notification counts down. Cancel with 3 power presses or its CANCEL button."),
    ]
    gps = "Location fix: GPS, else network, else last known (10 s limit), else “location unavailable”."
    if network == NETWORKS[0]:
        rows.append(("10 s", gps))
        rows.append(("10 s", "Alert SMS with Maps link sent to Guardian 1. Notification: “SMS sent to …”."))
        rows.append(("on arrival", "Guardian's phone: three strong vibrations, and an optional loud alarm (up to 1 minute)."))
    elif network == NETWORKS[1]:
        rows.append(("10 s", gps))
        rows.append(("10 s", "SMS to Guardian 1 failed: no network service. Notification: “Retrying…”."))
        rows.append(("+2 s", "Retried on the other SIM — delivered."))
    else:
        rows.append(("10 s", gps))
        rows.append(("10 s", "SMS failed: generic failure (SIM balance or SMS blocked). Notification says why."))
        rows.append(("every 30 s", "Retries, trying the other SIM first, up to 24 attempts, until one goes through."))
        rows.append(("10 s", "8-second audio clip recorded and saved on the phone."))
        return rows
    rows.append(("10 s", "8-second audio clip recorded and saved on the phone (not sent)."))
    if acked:
        rows.append(("on reply", "Guardian taps “I’m responding”. Their phone sends “YODHAV ACK”."))
        rows.append(("on reply", "Your phone gives one short, soft vibration (optional, no sound) and shows “Help is on the way”. Live updates and escalation stop."))
    else:
        rows.append(("60 s", "Live location update SMS to Guardian 1 (and every minute after)."))
        rows.append(("90 s", "No reply — urgent SMS to Guardian 2 (to Guardian 1 again if only one number is saved)."))
        rows.append(("10 min", "Live updates stop: “Live updates finished”."))
    rows.append(("any time", "“I’m safe” with your PIN stops the alerts and sends “YODHAV SAFE” to the guardians."))
    return rows


def finalize_alert(reason: str) -> None:
    network = st.session_state.get("em_net", NETWORKS[0])
    reply = st.session_state.get("em_reply", REPLIES[0])
    if network == NETWORKS[0]:
        channel = "Cellular SMS · no internet needed"
        delivery = "Delivered to Guardian 1"
        tone = "ok"
    elif network == NETWORKS[1]:
        channel = "SMS · retried on the other SIM"
        delivery = "Delivered after a retry"
        tone = "warn"
    else:
        channel = "Not sent yet · retrying"
        delivery = "Queued · retry every 30 s (max 24)"
        tone = "fail"

    st.session_state["alert"] = {
        "reason": reason,
        "trigger": st.session_state.get("em_trigger", TRIGGERS[0]),
        "network": network,
        "reply": reply,
        "channel": channel,
        "delivery": delivery,
        "tone": tone,
        "time": dt.datetime.now().strftime("%d %b %Y · %H:%M:%S"),
        "timeline": _timeline(network, reply),
    }
    st.session_state["phase"] = "sent"


# --------------------------------------------------------------------------- countdown


@st.fragment(run_every=1.0)
def countdown_stage() -> None:
    start = st.session_state.get("countdown_start", time.time())
    remaining = max(0.0, COUNTDOWN_SECONDS - (time.time() - start))

    if remaining <= 0:
        finalize_alert("Auto-sent after 10 seconds with no response")
        st.rerun()
        return

    seconds = int(math.ceil(remaining))
    circumference = 2 * math.pi * 60
    offset = circumference * (1 - remaining / COUNTDOWN_SECONDS)

    st.html(
        f'<div class="cd-panel">'
        f'<div class="cd-ring">'
        f'<svg viewBox="0 0 140 140">'
        f'<circle class="cd-track" cx="70" cy="70" r="60"/>'
        f'<circle class="cd-bar" cx="70" cy="70" r="60" stroke-dasharray="{circumference:.1f}" '
        f'style="--from:{offset:.1f};--dur:{remaining:.2f}s;"/>'
        f"</svg>"
        f'<div class="cd-center">'
        f'<div class="cd-num" key="{seconds}">{seconds}</div>'
        f'<div class="cd-unit">seconds</div>'
        f"</div></div>"
        f'<div class="cd-label"><span class="dot alert"></span> Silent countdown running</div>'
        f'<p class="cd-sub">Stay silent. The phone stays locked. The alert is sent automatically '
        f"unless you cancel.</p>"
        f"</div>"
    )

    if st.button("Cancel · 3 power presses", width="stretch", key="em_cancel"):
        cancel_alert()
        st.rerun()

    st.caption(
        "In the app: press the power button 3 times, or tap CANCEL on the lock-screen "
        "notification. The button above stands in for that gesture."
    )


# --------------------------------------------------------------------------- html bits


def _console(rows: list[tuple[str, str]]) -> str:
    body = "".join(
        f'<div class="console-row"><span class="k">{k}</span><span class="v">{v}</span></div>'
        for k, v in rows
    )
    return f'<div class="console">{body}</div>'


def _standby_html() -> str:
    rows = [
        ('<span class="dot on"></span> Status', "Standby"),
        ("Mode", "Emergency · discreet"),
        ("Trigger", st.session_state.get("em_trigger", TRIGGERS[0])),
        ("Screen", "Stays locked · no tapping needed"),
        ("Network", st.session_state.get("em_net", NETWORKS[0])),
        ("Guardians", "Guardian 1 first · Guardian 2 after 90 s"),
        ("Guard time", f"{COUNTDOWN_SECONDS} seconds · cancel with power ×3"),
    ]
    armed = st.session_state.get("em_armed", False)
    state_text = (
        "Armed. Shake the phone or press power — the guard stays silent."
        if armed
        else "Not armed yet. Arm Emergency Mode in the setup panel to begin."
    )
    state_color = "#8bf0e1" if armed else "#93a3bd"
    return (
        '<div class="standby">'
        '<div class="standby-orb">' + ui.SHIELD_SVG + "</div>"
        "<h4>Emergency console</h4>"
        f'<p style="color:{state_color};">{state_text}</p>'
        "</div>"
        + _console(rows)
    )


def _delivered_html(alert: dict) -> str:
    tone = alert["tone"]
    tick_cls = "" if tone == "ok" else f" {tone}"
    card_cls = "" if tone == "ok" else f" {tone}"
    icon = ui.CHECK_SVG if tone == "ok" else (
        '<svg viewBox="0 0 24 24" fill="none" stroke="#f6c453" stroke-width="2" '
        'stroke-linecap="round"><path d="M12 7v6"/><path d="M12 17h.01"/></svg>'
        if tone == "warn" else
        '<svg viewBox="0 0 24 24" fill="none" stroke="#ff4d5e" stroke-width="2" '
        'stroke-linecap="round"><path d="M12 7v6"/><path d="M12 17h.01"/></svg>'
    )
    title = {
        "ok": "Alert delivered by SMS",
        "warn": "Delivered after a retry",
        "fail": "Alert queued — retrying",
    }[tone]
    subtitle = {
        "ok": "Guardian 1 received the alert with a Maps link.",
        "warn": "The first SMS failed, so the app retried on the other SIM.",
        "fail": "No SMS could be sent. The app keeps retrying every 30 seconds.",
    }[tone]

    payload = [
        ("Trigger", alert["trigger"]),
        ("Reason", alert["reason"]),
        ("Channel", alert["channel"]),
        ("Delivery", alert["delivery"]),
        ("SMS text", ALERT_SMS),
        ("Location", f"{DEMO_LAT}° N, {DEMO_LNG}° E · demo coordinates"),
        ("Audio clip", "8 s clip saved on the phone"),
        ("Sent at", alert["time"]),
    ]
    rows = "".join(
        f'<div class="prow"><span class="k">{k}</span><span class="v">{html_lib.escape(v)}</span></div>'
        for k, v in payload
    )
    steps = "".join(
        f'<div class="prow"><span class="k">{k}</span><span class="v">{html_lib.escape(v)}</span></div>'
        for k, v in alert["timeline"]
    )

    return (
        f'<div class="deliver{card_cls}">'
        f'<div class="deliver-head">'
        f'<div class="tick{tick_cls}">{icon}</div>'
        f"<div><h4>{title}</h4><div class=\"sub\">{subtitle}</div></div>"
        f"</div>"
        f'<div class="payload">'
        f"{rows}"
        f"</div>"
        f'<div class="eyebrow" style="margin:.9rem 0 .4rem;">What happens next</div>'
        f'<div class="payload">{steps}</div></div>'
    )


def _cancelled_html() -> str:
    return (
        '<div class="deliver warn" style="border-color:rgba(148,163,184,.3);'
        'background:linear-gradient(165deg, rgba(148,163,184,.08), rgba(8,13,24,.85) 62%);">'
        '<div class="deliver-head">'
        '<div class="tick" style="background:rgba(148,163,184,.12);border-color:rgba(148,163,184,.4);">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="#c9d6ea" stroke-width="2.2" '
        'stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></div>'
        "<div><h4>Alert cancelled</h4>"
        '<div class="sub">The cancel gesture stopped the guard before anything was sent.</div>'
        "</div></div>"
        '<div class="payload">'
        '<div class="prow"><span class="k">Reason</span>'
        '<span class="v">Cancelled with 3 power presses within 10 seconds</span></div>'
        '<div class="prow"><span class="k">Sent</span>'
        '<span class="v">Nothing left the device</span></div>'
        "</div></div>"
    )


# --------------------------------------------------------------------------- page


def render() -> None:
    _init_state()

    # Safety net if the page is re-opened mid-countdown.
    if st.session_state["phase"] == "countdown":
        elapsed = time.time() - st.session_state.get("countdown_start", time.time())
        if elapsed >= COUNTDOWN_SECONDS:
            finalize_alert("Auto-sent after 10 seconds with no response")

    st.html(
        '<div class="sec-head" style="margin-top:.4rem;">'
        '<div class="eyebrow" style="color:#ff9aa4;">Mode 01 &middot; Emergency</div>'
        '<h2 class="sec-title" style="font-size:clamp(1.8rem,3.4vw,2.6rem);">'
        "Help without touching the screen</h2>"
        '<p class="sec-sub">This simulation follows the working Yodhav Android app: a locked phone, '
        "a physical trigger, a silent 10-second guard, then an SMS with the location to a guardian.</p></div>"
    )

    st.html(
        '<div class="notice" style="border-color:rgba(255,77,94,.3);'
        'background:linear-gradient(120deg, rgba(255,77,94,.1), rgba(9,14,26,.5));">'
        '<div class="ni">&#9888;</div><p><b>Prototype notice.</b> No real alerts are sent from this site. '
        "In a real emergency, call <b>112</b>. Shake and power-button detection depend on the phone "
        "maker's battery settings, and sending SMS needs signal and SIM balance.</p></div>"
    )

    st.html(
        '<div class="glass" style="padding:1rem 1.25rem;border-color:rgba(45,212,191,.3);">'
        '<div class="panel-title" style="margin-bottom:.35rem;"><span class="pt-ico" style="background:rgba(45,212,191,.14);'
        'border-color:rgba(45,212,191,.4);color:#8bf0e1;">&#10003;</span> '
        'Tested on real phones</div>'
        '<p style="color:#93a3bd;font-size:.8rem;line-height:1.6;margin:0 0 .7rem;">'
        'Samsung Galaxy F14 and M31, both on Android 14 &middot; 10 runs, every function worked in all of them (earlier build, v4)</p>'
        '<ul class="checklist do">'
        '<li><span class="ci">&#10003;</span><span>Alert SMS reached the guardian within 10 seconds in normal signal</span></li>'
        '<li><span class="ci">&#10003;</span><span>Location 40&ndash;80 m from the true position</span></li>'
        '<li><span class="ci">&#10003;</span><span>Cancel guard stopped the alert, from the app and the power button</span></li>'
        '<li><span class="ci">&#10003;</span><span>Weak signal: the alert still arrived, 1&ndash;1.5 minutes late</span></li>'
        '<li><span class="ci">&#10003;</span><span>Dual-SIM and single-SIM phones, 2 cases each</span></li>'
        '<li><span class="ci">&#10003;</span><span>Moving vehicle: 3 journeys of 20&ndash;30 minutes, location updates received (a second alert was triggered after the 10-minute update window)</span></li>'
        '<li><span class="ci">&#10003;</span><span>SMS only, with no internet</span></li>'
        '<li><span class="ci">&#10003;</span><span>SIM failover: no-balance BSNL SIM fell back to a Jio SIM</span></li>'
        '<li><span class="ci">&#10003;</span><span>Dual-SIM phone with only one SIM active</span></li>'
        '<li><span class="ci">&#10003;</span><span>SIM the app was set to use switched off</span></li>'
        '<li><span class="ci">&#10003;</span><span>Guardian 2 alerted after 90 s without a reply</span></li>'
        "</ul>"
        '<p style="color:#6d7f9b;font-size:.76rem;line-height:1.6;margin:.7rem 0 0;">'
        "A functional test on two phones, not a statistical study. The pilot will measure timing, false alarms and reliability at scale.</p></div>"
    )

    setup_col, stage_col = st.columns([1.02, 0.98], gap="large")

    with setup_col:
        with st.container(border=True, key="em_setup"):
            st.html(
                '<div class="panel-head">'
                '<div class="panel-title"><span class="pt-ico">&#9889;</span> Arm Emergency Mode</div>'
                '<span class="pill red">Hands-free</span></div>'
            )

            busy = st.session_state["phase"] == "countdown"
            st.radio(
                "Trigger",
                TRIGGERS,
                captions=TRIGGER_CAPTIONS,
                key="em_trigger",
                disabled=busy,
            )
            st.radio(
                "Network condition",
                NETWORKS,
                key="em_net",
                disabled=busy,
                help="Works without internet. Only cellular signal and SIM balance matter.",
            )
            st.radio(
                "Guardian response",
                REPLIES,
                key="em_reply",
                disabled=busy,
                help="If nobody replies within 90 seconds, Guardian 2 is alerted.",
            )

            armed = st.toggle("Arm Emergency Mode (PIN set once in the app)", key="em_armed")
            if st.session_state.get("em_hint"):
                st.caption(f":red[{st.session_state['em_hint']}]")

            phase_idle = st.session_state["phase"] == "idle"
            st.button(
                "Simulate the trigger",
                type="primary",
                width="stretch",
                on_click=start_alert,
                disabled=not armed or not phase_idle,
            )
            st.caption(
                "Demo control only. On the phone the trigger is the shake or the power "
                "presses themselves, with the screen off."
            )

    with stage_col:
        with st.container(border=True, key="em_stage"):
            st.html(
                '<div class="panel-head">'
                '<div class="panel-title"><span class="pt-ico" style="background:rgba(56,189,248,.13);'
                'border-color:rgba(56,189,248,.35);">&#9678;</span> Live console</div>'
                '<span class="pill blue">Simulation</span></div>'
            )

            phase = st.session_state["phase"]
            if phase == "idle":
                ui.raw(_standby_html())
            elif phase == "countdown":
                countdown_stage()
            elif phase == "sent" and st.session_state.get("alert"):
                ui.raw(_delivered_html(st.session_state["alert"]))
                st.button(
                    "Start a new simulation",
                    width="stretch",
                    on_click=reset_simulation,
                )
            else:
                ui.raw(_cancelled_html())
                st.button(
                    "Return to standby",
                    width="stretch",
                    on_click=reset_simulation,
                )

    ui.sec(
        "Trigger options",
        "Two hands-free triggers",
        "Both work with the phone locked in a pocket or bag. Nothing to unlock, open or type.",
    )
    st.html(
        '<div class="card-grid g3">'
        '<div class="mini"><div class="mi" style="color:#a9e1ff;">&#8644;</div>'
        "<h4>Shake 4 times</h4><p>Four hard shakes within 1.5 seconds, read by the motion sensor "
        "while a background service keeps the phone listening.</p></div>"
        '<div class="mini"><div class="mi" style="color:#8bf0e1;">&#9211;</div>'
        "<h4>Power button 5 times</h4><p>Five screen on/off presses within 5 seconds. Works on most "
        "phones, not all.</p></div>"
        '<div class="mini"><div class="mi" style="color:#f8d792;">&#9728;</div>'
        "<h4>Armed once</h4><p>Set up and armed in advance with a PIN. In the moment, no screen "
        "interaction is needed.</p></div>"
        "</div>"
    )

    ui.sec(
        "The silent 10 seconds",
        "Designed to prevent accidental alerts",
        "A vibration and a lock-screen notification mark the guard. No sound, nothing that gives the alert away.",
    )
    st.html(
        '<div class="card-grid g3">'
        '<div class="mini"><div class="mi" style="color:#ff8f9a;">&#10005;</div>'
        "<h4>Cancel</h4><p>Press the power button 3 times, or tap CANCEL on the notification. "
        "Nothing is sent.</p></div>"
        '<div class="mini"><div class="mi" style="color:#f8d792;">&#8635;</div>'
        "<h4>No response</h4><p>After 10 seconds the app takes a GPS fix and texts a Maps link to "
        "Guardian 1, then records an 8-second audio clip.</p></div>"
        '<div class="mini"><div class="mi" style="color:#8bf0e1;">&#10003;</div>'
        "<h4>I&rsquo;m safe</h4><p>A PIN-protected stop ends the alerts and tells the guardians.</p></div>"
        "</div>"
    )
    ui.sec(
        "Setting it up",
        "Done once, in advance, on the sender's phone",
        "These are the steps on the app's Emergency screen before the phone goes into a pocket.",
    )
    st.html(
        '<div class="card-grid g3">'
        '<div class="mini"><div class="mi" style="color:#8bf0e1;">&#9743;</div>'
        "<h4>Guardian numbers</h4><p>Guardian 1 is required, Guardian 2 is optional. Entered with the "
        "country code, for example +91.</p></div>"
        '<div class="mini"><div class="mi" style="color:#f8d792;">&#9919;</div>'
        "<h4>Safe PIN</h4><p>4 to 8 digits, required before arming. The same PIN stops the alerts later, "
        "from the notification or the app, even on a locked screen.</p></div>"
        '<div class="mini"><div class="mi" style="color:#a9e1ff;">&#9993;</div>'
        "<h4>Which SIM sends</h4><p>Phone default, SIM 1 or SIM 2. If one SIM fails, the app tries the "
        "other active SIM.</p></div>"
        '<div class="mini"><div class="mi" style="color:#ff8f9a;">&#9881;</div>'
        "<h4>Permissions</h4><p>Location, microphone, SMS, phone state and notifications. Android 12 and later "
        "show a microphone or location indicator, so capture is not invisible.</p></div>"
        '<div class="mini"><div class="mi" style="color:#8bf0e1;">&#9654;</div>'
        "<h4>Arm, disarm, test</h4><p>&ldquo;Save and ARM&rdquo; starts a background service with a "
        "&ldquo;Yodhav is armed&rdquo; notification. DISARM stops it. &ldquo;Test: trigger now&rdquo; starts a "
        "drill; its alert is marked TEST. so the guardian&rsquo;s alarm stays quiet.</p></div>"
        '<div class="mini"><div class="mi" style="color:#f8d792;">&#127760;</div>'
        "<h4>Language and battery</h4><p>English / Malayalam switch on the home screen (Malayalam wording "
        "awaits a native-speaker review). Battery set to Unrestricted; Autostart on Xiaomi, Oppo and Vivo.</p></div>"
        "</div>"
    )

    st.html(
        '<p style="color:#6d7f9b;font-size:.76rem;line-height:1.6;margin:.7rem 0 0;">'
        "Not in the current app: camera snapshots, a secret-letter or decoy-PIN trigger, media upload, sending over data or Wi-Fi when SMS fails, "
        "and a nearby-phone relay. A smartwatch or ring heart-rate trigger is an exploratory idea: heart rate also rises with exercise and anxiety, "
        "so it would only start the same 10-second cancel guard. These are planned for the pilot.</p>"
    )

    _remember_settings()
