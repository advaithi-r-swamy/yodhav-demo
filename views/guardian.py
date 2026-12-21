"""Guardian Mode — what the family / teacher / officer phone shows (mirrors GuardianActivity + SmsReceiver)."""

import datetime as dt
import html as html_lib

import streamlit as st

import ui

SENDER = "+91 00000 00000"
LAT, LNG = 9.5916, 76.5222  # the demo point the Android app's "simulate" button uses
MAPS_URL = f"https://maps.google.com/?q={LAT},{LNG}"


def _init() -> None:
    st.session_state.setdefault("gd_alert", None)
    st.session_state.setdefault("gd_acked", False)
    st.session_state.setdefault("gd_safe", False)


def _simulate_alert() -> None:
    st.session_state["gd_alert"] = dt.datetime.now().strftime("%d %b %Y %H:%M:%S")
    st.session_state["gd_acked"] = False
    st.session_state["gd_safe"] = False


def _respond() -> None:
    st.session_state["gd_acked"] = True


def _mark_safe() -> None:
    st.session_state["gd_safe"] = True


def _reset() -> None:
    st.session_state["gd_alert"] = None
    st.session_state["gd_acked"] = False
    st.session_state["gd_safe"] = False


def _rows(rows: list[tuple[str, str]]) -> str:
    body = "".join(
        f'<div class="prow"><span class="k">{html_lib.escape(k)}</span>'
        f'<span class="v">{html_lib.escape(v)}</span></div>'
        for k, v in rows
    )
    return f'<div class="payload">{body}</div>'


def _notice(title: str, text: str, tone: str = "teal") -> str:
    color = {"teal": "45,212,191", "red": "255,77,94"}[tone]
    return (
        f'<div class="notice" style="border-color:rgba({color},.35);'
        f'background:linear-gradient(120deg, rgba({color},.1), rgba(9,14,26,.5));">'
        f'<div class="ni">&#128276;</div><p><b>{html_lib.escape(title)}</b><br>'
        f"{html_lib.escape(text)}</p></div>"
    )


def render() -> None:
    _init()
    alert = st.session_state["gd_alert"]
    acked = st.session_state["gd_acked"]
    safe = st.session_state["gd_safe"]

    st.html(
        '<div class="sec-head" style="margin-top:.4rem;">'
        '<div class="eyebrow teal">Mode &middot; Guardian</div>'
        '<h2 class="sec-title" style="font-size:clamp(1.8rem,3.4vw,2.6rem);">'
        "The other phone: see the alert, open the map, reply</h2>"
        '<p class="sec-sub">Guardian Mode is for family, a teacher or an officer. It runs on a second phone, '
        "receives the alert SMS even when the app is closed, and lets the guardian answer. "
        "This page mirrors the Android app&rsquo;s Guardian screen.</p></div>"
    )

    guardian_col, sender_col = st.columns(2, gap="large")

    with guardian_col:
        with st.container(border=True, key="gd_phone"):
            st.html(
                '<div class="panel-head"><div class="panel-title">'
                '<span class="pt-ico" style="background:rgba(45,212,191,.14);border-color:rgba(45,212,191,.4);'
                'color:#8bf0e1;">&#9743;</span> Guardian phone</div>'
                '<span class="pill green">Simulation</span></div>'
            )
            st.button(
                "Demo: simulate an incoming alert",
                type="primary",
                width="stretch",
                on_click=_simulate_alert,
                key="gd_sim",
            )
            st.caption("Same button as in the app, so the screen can be shown without SIMs or signal.")

            if alert is None:
                st.html(
                    '<div class="standby"><h4>Guardian Mode</h4>'
                    "<p>No alerts yet. Waiting for an alert from an Emergency Mode phone.</p></div>"
                )
            else:
                st.html(
                    _notice(
                        f"Yodhav alert from {SENDER}",
                        "Someone needs help. Tap to see location.",
                        "red",
                    )
                )
                st.html(
                    _rows(
                        [
                            ("Alert from", SENDER),
                            ("Last update", alert),
                            ("Location", f"{LAT}, {LNG}"),
                        ]
                    )
                )
                st.link_button("Open location in Maps", MAPS_URL, width="stretch")
                st.button(
                    "I'm responding",
                    width="stretch",
                    on_click=_respond,
                    disabled=acked,
                    key="gd_respond",
                )
                if acked:
                    st.caption("Reply sent: “YODHAV ACK: a guardian is responding.”")
                st.button(
                    "Simulate: sender marks themselves safe",
                    width="stretch",
                    on_click=_mark_safe,
                    disabled=safe,
                    key="gd_safe_btn",
                )
                if safe:
                    st.html(_notice("Marked safe", "The sender says they are safe.", "teal"))
                st.button("Clear the demo", width="stretch", on_click=_reset, key="gd_reset")

    with sender_col:
        with st.container(border=True, key="gd_sender"):
            st.html(
                '<div class="panel-head"><div class="panel-title">'
                '<span class="pt-ico">&#9889;</span> Sender&rsquo;s phone</div>'
                '<span class="pill blue">What they see</span></div>'
            )
            if alert is None:
                st.html(
                    '<div class="standby"><h4>Waiting</h4>'
                    "<p>Press the demo button on the guardian phone to start.</p></div>"
                )
            else:
                rows = [
                    ("Alert SMS", "Delivered to Guardian 1"),
                    ("Audio clip", "8 s, saved on this phone only"),
                ]
                if safe:
                    rows.append(("Status", "Marked safe. Yodhav is armed"))
                elif acked:
                    rows.append(("Status", "Help is on the way — A guardian is responding."))
                    rows.append(("Live updates", "Stopped after the reply"))
                else:
                    rows.append(("Status", "Waiting for a reply · updates every minute"))
                    rows.append(("Escalation", "Guardian 2 alerted at 90 s without a reply"))
                st.html(_rows(rows))
                if acked and not safe:
                    st.html(_notice("Help is on the way", "A guardian is responding.", "teal"))

    ui.sec(
        "How it behaves",
        "What the guardian phone does",
        "These match the Android app. The guardian does not need to open the app to be alerted.",
    )
    st.html(
        '<div class="card-grid g3">'
        '<div class="mini"><div class="mi" style="color:#ff8f9a;">&#9993;</div>'
        "<h4>Alert by SMS</h4><p>A text starting &ldquo;YODHAV ALERT&rdquo; is picked up even with the app "
        "closed. It shows a high-priority notification with the sender.</p></div>"
        '<div class="mini"><div class="mi" style="color:#a9e1ff;">&#9678;</div>'
        "<h4>Screen refreshes itself</h4><p>The Guardian screen shows sender, time and coordinates and "
        "refreshes every 3 seconds. Updates (&ldquo;YODHAV UPDATE&rdquo;) arrive each minute without a new "
        "notification.</p></div>"
        '<div class="mini"><div class="mi" style="color:#8bf0e1;">&#10003;</div>'
        "<h4>Reply and safe</h4><p>&ldquo;I&rsquo;m responding&rdquo; sends &ldquo;YODHAV ACK&rdquo;. If "
        "the sender is safe, a &ldquo;Marked safe&rdquo; notification arrives.</p></div>"
        "</div>"
    )
    ui.sec(
        "Setting up a guardian",
        "Two phones, one number each",
        "Install the app on both phones. Enter the guardian phone&rsquo;s number on the sender&rsquo;s phone.",
    )
    st.html(
        '<div class="glass" style="padding:1.1rem 1.25rem;"><ul class="checklist do">'
        '<li><span class="ci">&#10003;</span><span>Allow SMS, notifications and phone-state permissions on the guardian phone.</span></li>'
        '<li><span class="ci">&#10003;</span><span>Keep the app installed. Some phone makers need battery set to Unrestricted.</span></li>'
        '<li><span class="ci">&#10003;</span><span>Guardian 2 is optional. With one number, the urgent reminder at 90 s goes to Guardian 1 again.</span></li>'
        '<li><span class="ci">&#10003;</span><span>Needs cellular signal and SIM balance on the sender&rsquo;s phone; no internet is required.</span></li>'
        "</ul></div>"
    )
