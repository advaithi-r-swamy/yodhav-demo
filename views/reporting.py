"""Mode 02 — secure community reporting form and session report tracker."""

import datetime as dt
import html as html_lib
import random
import string

import streamlit as st

import ui

CATEGORIES = [
    "Suspected peddling or sale",
    "Public consumption",
    "Sale near a school or college",
    "Online promotion or home delivery",
    "Other suspected activity",
]

STATUSES = [
    "Received · awaiting verification",
    "Under verification",
    "Forwarded to authorised team",
]

STATUS_TONES = ["blue", "amber", "green"]


def _new_id() -> str:
    digits = "".join(random.choices(string.digits, k=4))
    letters = "".join(random.choices(string.ascii_uppercase, k=3))
    return f"YDH-{digits}-{letters}"


def _tracker_html(report: dict, age: int) -> str:
    level = min(age, 2)
    tone = STATUS_TONES[level]
    bars = "".join('<i class="on"></i>' if i <= level else "<i></i>" for i in range(4))
    desc = html_lib.escape(report["desc"])
    if len(desc) > 170:
        desc = desc[:167].rstrip() + "…"
    anonymous_chip = (
        ui.chip("Anonymous", "green") if report["anonymous"] else ui.chip("Identified", "blue")
    )
    evidence_chip = (
        ui.chip(f"Evidence · {report['evidence']}", "amber")
        if report["evidence"]
        else ui.chip("No evidence", "")
    )
    return (
        f'<div class="report">'
        f'<div class="rhead"><span class="rid">{report["id"]}</span>'
        f'{ui.chip(report["status"], tone)}</div>'
        f'<div class="rdesc">{desc}</div>'
        f'<div class="rmeta">{ui.chip(report["category"], "")}{anonymous_chip}'
        f'{ui.chip("Location · " + report["location"], "")}{evidence_chip}'
        f'{ui.chip(report["time"], "")}</div>'
        f'<div class="rbar">{bars}</div>'
        f"</div>"
    )


def render() -> None:
    st.session_state.setdefault("reports", [])
    st.session_state.setdefault("last_report", None)

    st.html(
        '<div class="sec-head" style="margin-top:.4rem;">'
        '<div class="eyebrow teal">Mode 02 &middot; Reporting &middot; Phase 2</div>'
        '<h2 class="sec-title" style="font-size:clamp(1.8rem,3.4vw,2.6rem);">'
        "Report suspected drug activity securely</h2>"
        '<p class="sec-sub">Share what you noticed. Your report travels through a secure channel to '
        "authorised police or excise teams &mdash; never to the public.</p></div>"
    )

    st.html(
        '<div class="notice"><div class="ni">&#9432;</div><p><b>Phase 2 &middot; planned.</b> '
        "Reporting Mode is not in the current Android app, which covers Emergency and Guardian modes. "
        "This page is a design preview to test with Kerala Police and the Excise Department.</p></div>"
    )

    st.html(
        '<div class="notice"><div class="ni">&#9878;</div>'
        "<p><b>Safe, responsible reporting.</b> Reports go only to authorised, verified police or excise "
        "channels. Never approach, confront or follow a suspected dealer to collect evidence &mdash; "
        "observe from a safe distance and share only what you noticed.</p></div>"
    )

    form_col, side_col = st.columns([1.15, 0.85], gap="large")

    with form_col:
        if st.session_state["last_report"]:
            last = st.session_state["last_report"]
            ui.raw(
                '<div class="success-card">'
                '<div style="display:flex;align-items:center;gap:.7rem;">'
                f'<div class="tick">{ui.CHECK_SVG}</div>'
                "<div><h4>Report received securely</h4>"
                f'<p>Sent through the secure channel to the authorised team. '
                f'{"Your identity is not attached to this report." if last["anonymous"] else "Your report is marked as identified for follow-up."}</p>'
                f'</div></div>'
                f'<span class="sid">Reference&nbsp; {last["id"]}</span>'
                "</div>"
            )

        with st.container(border=True, key="rp_form"):
            st.html(
                '<div class="panel-head">'
                '<div class="panel-title"><span class="pt-ico" style="background:rgba(45,212,191,.13);'
                'border-color:rgba(45,212,191,.35);">&#9998;</span> Report form</div>'
                '<span class="pill green">Encrypted</span></div>'
            )

            with st.form("report_form", clear_on_submit=True, border=False):
                category = st.selectbox("What did you notice?", CATEGORIES)
                description = st.text_area(
                    "Short description",
                    height=130,
                    max_chars=600,
                    placeholder=(
                        "Describe what you noticed: what, where and when. "
                        "Do not include personal guesses — only what you observed."
                    ),
                )
                evidence = st.file_uploader(
                    "Optional photo or video evidence",
                    type=["jpg", "jpeg", "png", "mp4", "mov", "pdf"],
                    help="Only upload media you captured safely. Never put yourself at risk to get it.",
                )

                st.html(
                    '<div style="font-family:JetBrains Mono,monospace;font-size:.62rem;'
                    'letter-spacing:.14em;text-transform:uppercase;color:#6d7f9b;margin:.25rem 0 -.2rem;">'
                    "Sharing preferences</div>"
                )
                share_location = st.toggle(
                    "Share my location",
                    value=True,
                    key="rp_share",
                    help="Location is shared only if you switch this on.",
                )
                landmark = st.text_input(
                    "Area or landmark (optional)",
                    placeholder="e.g. Near the bus stand, Ward 4",
                )
                anonymous = st.toggle(
                    "Submit anonymously",
                    value=True,
                    key="rp_anon",
                    help="Anonymous submission where supported by the authorised reporting process.",
                )
                consent = st.checkbox(
                    "I confirm this report is truthful, and I will not approach, confront or follow anyone."
                )

                submitted = st.form_submit_button(
                    "Submit report securely",
                    type="primary",
                    width="stretch",
                )

                if submitted:
                    errors = []
                    if len(description.strip()) < 20:
                        errors.append("Please describe what you noticed in at least 20 characters.")
                    if not consent:
                        errors.append("Please confirm the truthfulness and safety statement.")
                    if errors:
                        for message in errors:
                            st.error(message)
                    else:
                        if share_location:
                            location = landmark.strip() or "Current GPS position attached"
                        else:
                            location = "Not shared"
                        report = {
                            "id": _new_id(),
                            "category": category,
                            "desc": description.strip(),
                            "anonymous": anonymous,
                            "location": location,
                            "evidence": evidence.name if evidence else None,
                            "time": dt.datetime.now().strftime("%d %b · %H:%M"),
                            "status": STATUSES[0],
                        }
                        st.session_state["reports"].insert(0, report)
                        st.session_state["last_report"] = report
                        st.toast("Report submitted through the secure channel", icon="✅")
                        st.rerun()

            st.caption(
                "Simulation only — reports submitted here stay in this browser session and are not "
                "transmitted to the Kerala Police or Excise Department."
            )

    with side_col:
        st.html(
            '<div class="glass" style="padding:1.2rem 1.25rem;">'
            '<div class="panel-title" style="margin-bottom:.9rem;">'
            '<span class="pt-ico" style="background:rgba(56,189,248,.13);border-color:rgba(56,189,248,.35);">'
            "&#10148;</span> How your report travels</div>"
            '<div class="tl" style="padding-left:1.55rem;">'
            '<div class="tl-item" style="padding:.8rem .9rem;">'
            '<div class="tstep">Step 01</div><h4 style="font-size:.86rem;">Submitted securely</h4>'
            '<p style="font-size:.78rem;">The report is transmitted over an encrypted channel. '
            "You receive a reference number.</p></div>"
            '<div class="tl-item gold" style="padding:.8rem .9rem;">'
            '<div class="tstep">Step 02</div><h4 style="font-size:.86rem;">Screened for verification</h4>'
            '<p style="font-size:.78rem;">Authorised staff check the details and safeguards help '
            "address misuse or false reports.</p></div>"
            '<div class="tl-item teal" style="padding:.8rem .9rem;margin-bottom:0;">'
            '<div class="tstep">Step 03</div><h4 style="font-size:.86rem;">Forwarded for action</h4>'
            '<p style="font-size:.78rem;">Verified reports reach the appropriate authorised police or '
            "excise team.</p></div>"
            "</div></div>"
        )
        st.html(
            '<div class="glass" style="margin-top:.9rem;padding:1.2rem 1.25rem;">'
            '<div class="panel-title" style="margin-bottom:.8rem;">'
            '<span class="pt-ico" style="background:rgba(246,196,83,.13);border-color:rgba(246,196,83,.35);">'
            "&#9878;</span> Before you submit</div>"
            '<ul class="checklist do">'
            '<li><span class="ci">&#10003;</span><span>Share only what you personally noticed.</span></li>'
            '<li><span class="ci">&#10003;</span><span>Keep a safe distance and stay out of sight.</span></li>'
            '<li><span class="ci">&#10003;</span><span>Switch off location sharing if you prefer.</span></li>'
            '<li><span class="ci">&#10003;</span><span>Choose anonymous if you do not want to be identified.</span></li>'
            "</ul></div>"
        )

    ui.sec(
        "Session tracker",
        "Reports submitted in this session",
        "A live look at how the prototype tracks each report from receipt to forwarding.",
        tone="teal",
    )
    reports = st.session_state["reports"]
    if not reports:
        st.html(
            '<div class="glass" style="text-align:center;padding:2rem 1.2rem;">'
            '<div style="font-size:1.4rem;margin-bottom:.4rem;opacity:.7;">&#9671;</div>'
            '<div style="font-family:Sora,sans-serif;font-weight:600;font-size:.95rem;">No reports yet</div>'
            '<p style="color:#93a3bd;font-size:.82rem;margin:.35rem auto 0;max-width:46ch;line-height:1.6;">'
            "Submit the form above to see how a report is referenced, tracked and moved through "
            "the authorised reporting process.</p></div>"
        )
    else:
        cards = []
        total = len(reports)
        for index, report in enumerate(reports):
            age = total - 1 - index
            report["status"] = STATUSES[min(age, 2)]
            cards.append(_tracker_html(report, age))
        st.html("".join(cards))
        st.caption("Demo statuses progress with each new report so you can see the full journey.")
