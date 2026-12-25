"""Pilot plan, stakeholders, test targets and conclusion."""

import streamlit as st

import ui

STAKEHOLDERS = """
<div class="card-grid g3">
  <div class="mini">
    <div class="mi" style="color:#a9e1ff;">&#9733;</div>
    <h4>Kerala Police</h4>
    <p>Guides the emergency response flow, verifies recipients and defines how alerts reach
    the right control room.</p>
    <span class="tag">Guidance &amp; verification</span>
  </div>
  <div class="mini">
    <div class="mi" style="color:#f8d792;">&#9878;</div>
    <h4>Excise Department</h4>
    <p>Advises on how guardian alerts should reach officers, and on the authorised response process.</p>
    <span class="tag">Authorised response</span>
  </div>
  <div class="mini">
    <div class="mi" style="color:#8bf0e1;">&#10047;</div>
    <h4>Vimukthi Mission</h4>
    <p>Brings the anti-drug mission's awareness network, school connections and rehabilitation
    perspective to the pilot.</p>
    <span class="tag">Community &amp; awareness</span>
  </div>
</div>
"""

TIMELINE = """
<div class="tl">
  <div class="tl-item">
    <div class="tstep">Phase 01 &middot; Prepare</div>
    <h4>Consultation and design</h4>
    <p>Work with Kerala Police, the Excise Department and the Vimukthi anti-drug mission to define
    verified channels, permissions, data safeguards and the response process.</p>
    <div class="chips"><span class="pill blue">Stakeholder workshops</span><span class="pill">Privacy review</span><span class="pill">Channel setup</span></div>
  </div>
  <div class="tl-item gold">
    <div class="tstep">Phase 02 &middot; Pilot</div>
    <h4>A small pilot in one school or one panchayat</h4>
    <p>Introduce the app to a small, supported community with clear consent, awareness sessions
    and a direct line to the authorised response team.</p>
    <div class="chips"><span class="pill amber">Single school / panchayat</span><span class="pill">Consent first</span><span class="pill">Awareness sessions</span></div>
  </div>
  <div class="tl-item">
    <div class="tstep">Phase 03 &middot; Test</div>
    <h4>Measure what matters</h4>
    <p>Test alert reliability, SMS delivery, privacy protections, reporting security and the
    process for responding to alerts &mdash; using real drills and supervised simulations.</p>
    <div class="chips"><span class="pill blue">Alert reliability</span><span class="pill blue">SMS delivery</span><span class="pill blue">Privacy protections</span><span class="pill blue">Guardian alarm &amp; vibration</span><span class="pill blue">Response process</span></div>
  </div>
  <div class="tl-item teal">
    <div class="tstep">Phase 04 &middot; Decide</div>
    <h4>Review, refine and scale responsibly</h4>
    <p>Publish findings to the partner teams, correct weaknesses, and expand only after the pilot
    proves safe, reliable and trusted by users.</p>
    <div class="chips"><span class="pill green">Findings review</span><span class="pill green">Refinement</span><span class="pill green">Scale-up decision</span></div>
  </div>
</div>
"""


def _metric(name: str, target: int, label: str, delay: int) -> str:
    return (
        f'<div class="metric">'
        f'<div class="mhead"><span class="mname">{name}</span>'
        f'<span class="mval">{label}</span></div>'
        f'<div class="mbar"><i style="width:{target}%;animation-delay:{delay}s;"></i></div>'
        f"</div>"
    )


METRICS = (
    _metric("Alert reliability", 95, "target · alerts delivered", 0)
    + _metric("SMS fallback delivery", 90, "target · no-data scenarios", 1)
    + _metric("Privacy protections", 100, "required · consent before sharing", 2)
    + _metric("Guardian notices the alert", 90, "target · by vibration or alarm", 3)
    + _metric("Response process", 90, "target · alerts acted on quickly", 4)
)


def render() -> None:
    st.html(
        '<div class="sec-head" style="margin-top:.4rem;">'
        '<div class="eyebrow gold">Pilot plan &amp; conclusion</div>'
        '<h2 class="sec-title" style="font-size:clamp(1.8rem,3.4vw,2.6rem);">'
        "Proven small, before it grows</h2>"
        '<p class="sec-sub">The idea can first be tested through a small pilot in one school or one '
        "panchayat, with guidance from Kerala Police, the Excise Department and the Vimukthi anti-drug mission.</p></div>"
    )

    ui.sec(
        "Who guides the pilot",
        "Three partners, one shared responsibility",
        tone="gold",
    )
    st.html(STAKEHOLDERS)

    ui.sec(
        "Roadmap",
        "From concept to a trusted pilot",
        "Each phase ends with a clear decision point before the next one begins.",
    )
    st.html(TIMELINE)

    ui.sec(
        "What the pilot tests",
        "Evidence we want to collect",
        "Targets shown are the goals for the pilot &mdash; they are measured during drills and reviewed with partner teams.",
        tone="teal",
    )
    left, right = st.columns([1.05, 0.95], gap="large")
    with left:
        st.html(f'<div class="glass" style="padding:1.25rem 1.3rem;">{METRICS}</div>')
    with right:
        st.html(
            '<div class="glass" style="padding:1.25rem 1.3rem;">'
            '<div class="panel-title" style="margin-bottom:.85rem;">'
            '<span class="pt-ico" style="background:rgba(56,189,248,.13);border-color:rgba(56,189,248,.35);">'
            "&#9745;</span> Pilot scope</div>"
            '<ul class="checklist do">'
            '<li><span class="ci">&#10003;</span><span>One school or one panchayat, with informed consent.</span></li>'
            '<li><span class="ci">&#10003;</span><span>Supervised tests of the silent 10-second guard and the cancel / auto-send paths.</span></li>'
            '<li><span class="ci">&#10003;</span><span>SMS fallback checks in areas with weak mobile data.</span></li>'
            '<li><span class="ci">&#10003;</span><span>Privacy review of location and audio handling, and of any future camera feature.</span></li>'
            '<li><span class="ci">&#10003;</span><span>Guardian vibration and alarm tested in class, at night and on silent mode.</span></li>'
            "</ul></div>"
        )

    ui.sec(
        "Budget",
        "A school-sized budget of about ₹5,500",
        "The app is already built and tested on our own Android phones, so the money goes to the pilot itself.",
        tone="gold",
    )
    st.html(
        '<div class="glass" style="padding:0;overflow:hidden;"><table class="cmp">'
        "<tr><th>What the fund is for</th><th>When</th><th>Amount</th></tr>"
        "<tr><td>Our own Android phones for testing (in kind)</td><td>Throughout</td><td>₹0</td></tr>"
        "<tr><td>Printed consent forms and approval letters</td><td>Month 1</td><td>₹1,200</td></tr>"
        "<tr><td>SIM recharge, SMS credit and backup storage</td><td>Months 2–3</td><td>₹1,700</td></tr>"
        "<tr><td>Survey sheets and awareness material</td><td>Months 4–5</td><td>₹1,000</td></tr>"
        "<tr><td>Travel for pilot visits and agency meetings</td><td>Months 4–5</td><td>₹1,200</td></tr>"
        "<tr><td>Contingency</td><td>Month 6</td><td>₹400</td></tr>"
        '<tr><td><b>Total</b></td><td></td><td class="yes"><b>₹5,500</b></td></tr>'
        "</table></div>"
    )

    st.html(
        '<div class="cta">'
        '<div class="cta-orb"></div>'
        '<div class="eyebrow" style="justify-content:center;color:#f8d792;">Conclusion</div>'
        '<div class="quote">&ldquo;Silent help. Safer communities.&rdquo;</div>'
        '<p>The Yodhav Smart Dual-Mode Safety System aims to connect immediate emergency support '
        "with a trusted guardian who notices and responds &mdash; so that asking for help is always possible, even when "
        "speaking is not.</p>"
        "</div>"
    )

    c1, c2 = st.columns(2, gap="medium")
    with c1:
        st.button(
            "Try Emergency Mode",
            type="primary",
            width="stretch",
            on_click=ui.go,
            args=("Emergency Mode",),
        )
    with c2:
        st.button(
            "Try Guardian Mode",
            width="stretch",
            on_click=ui.go,
            args=("Guardian Mode",),
        )
