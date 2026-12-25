"""Safety and privacy principles for the emergency alert and the guardian side."""

import streamlit as st

import ui

PRINCIPLES = """
<div class="card-grid g2">
  <div class="mini">
    <div class="mi" style="color:#8bf0e1;">&#9878;</div>
    <h4>Chosen guardians only</h4>
    <p>Alerts go by SMS only to the numbers the user saved in advance. They are never posted
    publicly or shared with anyone else.</p>
    <span class="tag">User-chosen recipients</span>
  </div>
  <div class="mini">
    <div class="mi" style="color:#a9e1ff;">&#9737;</div>
    <h4>Safeguards against misuse</h4>
    <p>A 10-second cancel window prevents false alarms, a PIN is needed to stop live alerts, and
    test alerts are marked TEST so they never ring a guardian&rsquo;s alarm.</p>
    <span class="tag">Cancel guard &amp; PIN</span>
  </div>
  <div class="mini">
    <div class="mi" style="color:#f8d792;">&#128274;</div>
    <h4>Secure data handling</h4>
    <p>Location and audio are handled securely and according to law, and only for the purpose they were shared for.
    The app has no internet permission, so nothing is uploaded to a server.</p>
    <span class="tag">Lawful &amp; minimal</span>
  </div>
  <div class="mini">
    <div class="mi" style="color:#ff8f9a;">&#9888;</div>
    <h4>Alarm is the guardian&rsquo;s choice</h4>
    <p>The loud alarm is optional and stops when the screen is opened or after 1 minute. A teacher in class
    can keep vibration only. A phone on full silent mode will not vibrate.</p>
    <span class="tag">Optional alarm</span>
  </div>
</div>
"""

COMPARE = """
<div class="glass" style="padding:0;overflow:hidden;">
  <table class="cmp">
    <tr><th style="width:24%;">Aspect</th><th>Emergency Mode</th><th>Guardian Mode</th></tr>
    <tr><td>Purpose</td><td>Ask for help without touching the screen.</td><td>Notice the alert, see where, and reply.</td></tr>
    <tr><td>Activated by</td><td class="yes">4 shakes or 5 power presses, with the phone locked.</td><td>An incoming &ldquo;YODHAV ALERT&rdquo; SMS, even with the app closed.</td></tr>
    <tr><td>Phone gives</td><td>One soft vibration when help is coming (optional, no sound).</td><td class="yes">Three strong vibrations, and an optional loud alarm up to 1 minute.</td></tr>
    <tr><td>Location</td><td>Sent as a Maps link, then every minute, to the saved guardians.</td><td>Shown on the Guardian screen and opened in Maps (needs data).</td></tr>
    <tr><td>Stopping</td><td>Cancel in 10 s, or &ldquo;I&rsquo;m safe&rdquo; with the PIN.</td><td class="yes">Opening the screen, replying, or a &ldquo;safe&rdquo; message stops the alarm.</td></tr>
    <tr><td>No connection</td><td>Plain SMS, retried on the other SIM every 30 s.</td><td>SMS arrives with signal; the map link needs data.</td></tr>
  </table>
</div>
"""

DATA_TABLE = """
<div class="glass" style="padding:0;overflow:hidden;">
  <table class="cmp">
    <tr><th>Information</th><th>When it is collected</th><th>Who can see it</th><th>User control</th></tr>
    <tr><td>Guardian numbers</td><td>Set up in advance</td><td>Stored on the phone</td><td>Editable any time</td></tr>
    <tr><td>GPS location</td><td>During an alert, then every minute</td><td>The chosen guardians</td><td class="yes">Cancel in 10 s, or stop with the PIN</td></tr>
    <tr><td>Audio clip</td><td>After an alert, 8 seconds</td><td>Saved on the phone</td><td class="yes">Microphone permission</td></tr>
    <tr><td>Camera image</td><td>Planned for the pilot</td><td>Not in the current app</td><td>&mdash;</td></tr>
    <tr><td>Reply SMS</td><td>When a guardian taps &ldquo;I&rsquo;m responding&rdquo;</td><td>The sender (also visible in the phone&rsquo;s messages)</td><td class="yes">Soft vibration can be switched off</td></tr>
  </table>
</div>
"""


def render() -> None:
    st.html(
        '<div class="sec-head" style="margin-top:.4rem;">'
        '<div class="eyebrow teal">Responsible by design</div>'
        '<h2 class="sec-title" style="font-size:clamp(1.8rem,3.4vw,2.6rem);">'
        "Safety &amp; privacy principles</h2>"
        '<p class="sec-sub">Trust is the foundation of the Yodhav system. These principles shape how '
        "alerts are delivered, how guardians are notified and what the app tells users before anything is shared.</p></div>"
    )

    st.html(PRINCIPLES)

    ui.sec(
        "How the two modes differ",
        "Emergency trigger vs. guardian alert",
        "Two phones, one app: the sender asks for help and the guardian notices and replies.",
    )
    st.html(COMPARE)

    ui.sec(
        "Data in plain sight",
        "What is shared, with whom, and when",
        "The app should explain what information is shared and obtain the required permissions before sharing it.",
        tone="gold",
    )
    st.html(DATA_TABLE)

    ui.sec(
        "For guardians and senders",
        "Do and don't",
        "A quick, calm reply is the most useful thing a guardian can do.",
        tone="teal",
    )
    left, right = st.columns(2, gap="medium")
    with left:
        st.html(
            '<div class="glass" style="padding:1.2rem 1.25rem;">'
            '<div class="panel-title" style="margin-bottom:.85rem;">'
            '<span class="pt-ico" style="background:rgba(45,212,191,.13);border-color:rgba(45,212,191,.35);">'
            "&#10003;</span> Always</div>"
            '<ul class="checklist do">'
            '<li><span class="ci">&#10003;</span><span>Choose guardians you trust and tell them they have been chosen.</span></li>'
            '<li><span class="ci">&#10003;</span><span>Guardians: keep the phone on vibrate or ring, and the app installed.</span></li>'
            '<li><span class="ci">&#10003;</span><span>Tap &ldquo;I&rsquo;m responding&rdquo; as soon as you can, then call or go.</span></li>'
            '<li><span class="ci">&#10003;</span><span>Use the Test button before relying on the app. Test alerts never ring the alarm.</span></li>'
            '<li><span class="ci">&#10003;</span><span>Call 112 in a real emergency.</span></li>'
            "</ul></div>"
        )
    with right:
        st.html(
            '<div class="glass" style="padding:1.2rem 1.25rem;">'
            '<div class="panel-title" style="margin-bottom:.85rem;">'
            '<span class="pt-ico">&#10005;</span> Never</div>'
            '<ul class="checklist dont">'
            '<li><span class="ci">&#10005;</span><span>Rely on the app alone. It needs signal and SIM balance.</span></li>'
            '<li><span class="ci">&#10005;</span><span>Put a guardian&rsquo;s phone on full silent mode if you expect an alert.</span></li>'
            '<li><span class="ci">&#10005;</span><span>Confront anyone yourself. Let the Police and Excise teams act.</span></li>'
            '<li><span class="ci">&#10005;</span><span>Share a live location link publicly.</span></li>'
            '<li><span class="ci">&#10005;</span><span>Send false alerts. The cancel guard is there to stop accidents.</span></li>'
            "</ul></div>"
        )

    st.html(
        '<div class="cta" style="margin-top:2.2rem;">'
        '<div class="cta-orb"></div>'
        '<div class="eyebrow" style="justify-content:center;color:#f8d792;">Consent before sharing</div>'
        '<div class="quote" style="font-size:clamp(1.25rem,2.4vw,1.7rem);">'
        "Nothing leaves the phone without the user&rsquo;s permission.</div>"
        '<p>Permissions for location, microphone, SMS and notifications are requested with a clear explanation, '
        "and can be withdrawn at any time.</p></div>"
    )
