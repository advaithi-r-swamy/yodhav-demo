"""Safety, privacy and responsible reporting principles."""

import streamlit as st

import ui

PRINCIPLES = """
<div class="card-grid g2">
  <div class="mini">
    <div class="mi" style="color:#8bf0e1;">&#9878;</div>
    <h4>Authorised channels only</h4>
    <p>Reports go only to authorised, verified police or excise channels. They are never posted
    publicly or shared with unauthorised people.</p>
    <span class="tag">Verified routing</span>
  </div>
  <div class="mini">
    <div class="mi" style="color:#a9e1ff;">&#9737;</div>
    <h4>Anonymous, with safeguards</h4>
    <p>Anonymous reporting is protected, while safeguards help address misuse and false reports
    so the channel stays trustworthy.</p>
    <span class="tag">Protected identity</span>
  </div>
  <div class="mini">
    <div class="mi" style="color:#f8d792;">&#128274;</div>
    <h4>Secure data handling</h4>
    <p>Personal information, location, audio and any report evidence are handled securely and according to law,
    and only for the purpose they were shared for.</p>
    <span class="tag">Lawful &amp; minimal</span>
  </div>
  <div class="mini">
    <div class="mi" style="color:#ff8f9a;">&#9888;</div>
    <h4>Never confront a suspect</h4>
    <p>Reporters should never approach, confront or follow suspected dealers to collect evidence.
    Observe safely and report what was noticed.</p>
    <span class="tag">Safety first</span>
  </div>
</div>
"""

COMPARE = """
<div class="glass" style="padding:0;overflow:hidden;">
  <table class="cmp">
    <tr><th style="width:24%;">Aspect</th><th>Emergency Mode</th><th>Reporting Mode</th></tr>
    <tr><td>Purpose</td><td>Get help to a person in immediate need.</td><td>Share information about suspected drug activity.</td></tr>
    <tr><td>Activated by</td><td class="yes">4 shakes or 5 power presses, with the phone locked.</td><td>A form opened directly in the app.</td></tr>
    <tr><td>Who receives it</td><td>The guardians the user chose (family, teacher, officer).</td><td>The appropriate authorised police or excise team.</td></tr>
    <tr><td>Location</td><td>Shared automatically as part of the alert, after prior setup.</td><td class="yes">Shared only if the user chooses to attach it.</td></tr>
    <tr><td>Identity</td><td>Known to chosen contacts.</td><td class="yes">Can be anonymous, where supported.</td></tr>
    <tr><td>Media</td><td>8-second audio clip saved on the phone. Camera snapshots are planned for the pilot.</td><td>Optional photo or video evidence uploaded by the reporter.</td></tr>
    <tr><td>No connection</td><td>Plain SMS, retried on the other SIM every 30 s.</td><td>Held securely and sent when a connection returns.</td></tr>
  </table>
</div>
"""

DATA_TABLE = """
<div class="glass" style="padding:0;overflow:hidden;">
  <table class="cmp">
    <tr><th>Information</th><th>When it is collected</th><th>Who can see it</th><th>User control</th></tr>
    <tr><td>Guardian numbers</td><td>Set up in advance</td><td>Stored on the phone</td><td>Editable any time</td></tr>
    <tr><td>GPS location</td><td>During an alert, or when attached to a report</td><td>Alert recipients / authorised team</td><td class="yes">Toggle before sharing in reports</td></tr>
    <tr><td>Audio clip</td><td>After an alert, 8 seconds</td><td>Saved on the phone</td><td class="yes">Microphone permission</td></tr>
    <tr><td>Camera image</td><td>Planned for the pilot</td><td>Not in the current app</td><td>&mdash;</td></tr>
    <tr><td>Report description</td><td>When a report is submitted</td><td>Authorised verified team</td><td>Submit anonymously if preferred</td></tr>
    <tr><td>Evidence file</td><td>When attached to a report</td><td>Authorised verified team</td><td class="yes">Optional</td></tr>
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
        "alerts are delivered, how reports are handled and what the app tells users before anything is shared.</p></div>"
    )

    st.html(PRINCIPLES)

    ui.sec(
        "How the two modes differ",
        "Emergency response vs. community reporting",
        "Both modes protect the user, but they handle information differently.",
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
        "For reporters",
        "Do and don't",
        "A safe report is a useful report. Your safety matters more than any photo or video.",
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
            '<li><span class="ci">&#10003;</span><span>Note what you saw, where and when, in your own words.</span></li>'
            '<li><span class="ci">&#10003;</span><span>Report from a safe place, away from the activity.</span></li>'
            '<li><span class="ci">&#10003;</span><span>Use the anonymous option if you do not want to be identified.</span></li>'
            '<li><span class="ci">&#10003;</span><span>Attach location only if you are comfortable sharing it.</span></li>'
            '<li><span class="ci">&#10003;</span><span>Keep your reference number to follow up.</span></li>'
            "</ul></div>"
        )
    with right:
        st.html(
            '<div class="glass" style="padding:1.2rem 1.25rem;">'
            '<div class="panel-title" style="margin-bottom:.85rem;">'
            '<span class="pt-ico">&#10005;</span> Never</div>'
            '<ul class="checklist dont">'
            '<li><span class="ci">&#10005;</span><span>Approach, confront or follow a suspected dealer.</span></li>'
            '<li><span class="ci">&#10005;</span><span>Pretend to be a buyer to collect evidence.</span></li>'
            '<li><span class="ci">&#10005;</span><span>Share unverified rumours as facts.</span></li>'
            '<li><span class="ci">&#10005;</span><span>Upload footage of others that you were not permitted to capture.</span></li>'
            '<li><span class="ci">&#10005;</span><span>Post your report or reference number publicly.</span></li>'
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
