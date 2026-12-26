"""Landing page: the story, the two modes and how the system behaves."""

from pathlib import Path

import streamlit as st

import ui

HERO = """
<section class="hero">
  <div class="orb orb-red"></div>
  <div class="orb orb-blue"></div>
  <div class="orb orb-teal"></div>
  <div class="hero-grid">
    <div class="hero-copy">
      <div class="badge"><span class="beacon"></span> YIP Innovation Project &middot; Kerala</div>
      <h1 class="hero-title">Silent help.<br><span class="grad">Safer communities.</span></h1>
      <div class="hero-kicker">The <b>Yodhav</b> Smart Dual-Mode Safety System</div>
      <p class="hero-lead">
        A discreet emergency trigger for the moments when you cannot unlock a phone,
        make a call or type a message &mdash; paired with a guardian phone that
        vibrates, can ring an alarm, and replies that help is coming.
      </p>
      <div class="hero-tags">
        <span>10-second silent countdown</span>
        <span>SMS fallback</span>
        <span>Guardian alarm</span>
      </div>
    </div>
    <div class="hero-visual">
      <div class="radar">
        <div class="radar-ring"></div>
        <div class="radar-ring r2"></div>
        <div class="radar-ring r3"></div>
        <div class="radar-sweep"></div>
        <div class="radar-core">__SHIELD__</div>
        <span class="radar-dot d-a"></span>
        <span class="radar-dot d-b"></span>
        <span class="radar-dot d-c"></span>
      </div>
    </div>
  </div>
</section>
""".replace("__SHIELD__", ui.SHIELD_SVG)

STATS = (
    '<div class="stats">'
    + ui.stat("10", "s", "Silent countdown before an alert is sent", 1)
    + ui.stat("0", "taps", "Screen touches needed to send an alert", 2)
    + ui.stat("2", "", "Modes &mdash; emergency trigger and guardian alert", 3)
    + ui.stat("0", "", "Data shared without the user's permission", 4)
    + "</div>"
)

GAP_QUOTE = """
<div class="glass" style="border-color:rgba(255,77,94,.24);
     background:linear-gradient(160deg, rgba(255,77,94,.09), rgba(8,13,24,.72) 60%);">
  <div class="eyebrow" style="color:#ff9aa4;">The existing gap</div>
  <div style="font-family:'Sora',sans-serif;font-weight:600;font-size:1.18rem;line-height:1.5;
              letter-spacing:-.015em;margin:.65rem 0 .7rem;">
    In a real emergency, a person may be threatened, pressured, or simply unable to
    safely unlock a phone, make a call, or type a message.
  </div>
  <p style="color:#93a3bd;font-size:.87rem;line-height:1.7;margin:0;">
    The Kerala Police &ldquo;Yodhav&rdquo; WhatsApp helpline already gives people a way to report
    drug-related concerns. What is missing is a faster, more discreet way to ask for
    help when speaking or typing is not an option.
  </p>
</div>
"""

GAP_CARDS = """
<div class="card-grid">
  <div class="mini">
    <div class="mi" style="color:#ff8f9a;">&#9678;</div>
    <h4>Threatened</h4>
    <p>Someone is watching. Unlocking the phone or opening a chat could expose the user.</p>
  </div>
  <div class="mini">
    <div class="mi" style="color:#f8d792;">&#9673;</div>
    <h4>Pressured</h4>
    <p>A phone call needs conversation. In a pressured situation, silence is safer.</p>
  </div>
  <div class="mini">
    <div class="mi" style="color:#a9e1ff;">&#9671;</div>
    <h4>Unable</h4>
    <p>Injury, panic or a locked screen can make typing a message impossible.</p>
  </div>
</div>
"""

MODES = """
<div class="modes">
  <div class="mode red">
    <div class="mnum">Mode 01</div>
    <h3>Emergency Mode</h3>
    <p>A hands-free trigger that works with the phone locked, when a call, unlock or message is not possible.</p>
    <ul>
      <li>Shake the phone 4 times, or press the power button 5 times</li>
      <li>Silent 10-second guard; cancel with 3 power presses</li>
      <li>A guardian phone shows the location and replies &ldquo;I&rsquo;m responding&rdquo;</li>
      <li>Automatic SMS to Guardian 1; Guardian 2 after 90 s without a reply</li>
      <li>GPS Maps link, live updates each minute until a reply (max 10 minutes), and an 8-second audio clip</li>
    </ul>
    <div class="mfoot"><span class="pill red">Silent</span><span class="pill">Discreet</span><span class="pill">Fast</span></div>
  </div>
  <div class="mode teal">
    <div class="mnum">Mode 02</div>
    <h3>Guardian Mode</h3>
    <p>The phone of a family member, teacher or officer: it notices the alert, shows where, and replies.</p>
    <ul>
      <li>Alert SMS is picked up even when the app is closed</li>
      <li>Three strong vibrations, and an optional loud alarm that rings up to 1 minute</li>
      <li>Location link now, then a new one every minute</li>
      <li>One tap &ldquo;I&rsquo;m responding&rdquo;: the sender feels one soft vibration, no sound</li>
    </ul>
    <div class="mfoot"><span class="pill green">Noticed</span><span class="pill">Optional alarm</span><span class="pill">Reply</span></div>
  </div>
</div>
"""

STEPS = """
<div class="steps">
  <div class="step">
    <div class="sn">1</div>
    <h4>Discreet trigger</h4>
    <p>Four shakes or five power presses are recognised by a background service, with the screen locked.</p>
  </div>
  <div class="step">
    <div class="sn">2</div>
    <h4>Silent countdown</h4>
    <p>A 10-second window begins with one short vibration and no sound. A lock-screen notification offers CANCEL.</p>
  </div>
  <div class="step">
    <div class="sn">3</div>
    <h4>Cancel if accidental</h4>
    <p>Three power presses, or the notification button, stop a false alarm. Otherwise nothing more is needed.</p>
  </div>
  <div class="step">
    <div class="sn">4</div>
    <h4>Help is notified</h4>
    <p>After 10 seconds an SMS with a Maps link goes to Guardian 1, whose phone vibrates and can ring an alarm. The guardian replies; your phone gives one soft vibration and shows &ldquo;Help is on the way&rdquo;.</p>
  </div>
</div>
"""

ALERT_ITEMS = """
<div class="card-grid g2">
  <div class="mini">
    <div class="mi" style="color:#ff8f9a;">&#9993;</div>
    <h4>Ready-made alert SMS</h4>
    <p>A fixed &ldquo;YODHAV ALERT&rdquo; text with a Maps link, so nothing has to be typed under pressure.</p>
  </div>
  <div class="mini">
    <div class="mi" style="color:#a9e1ff;">&#9678;</div>
    <h4>Available GPS location</h4>
    <p>A GPS fix at trigger time, then a live update every minute, sent only to the guardians the user chose.</p>
  </div>
  <div class="mini">
    <div class="mi" style="color:#8bf0e1;">&#9673;</div>
    <h4>8-second audio clip</h4>
    <p>Recorded and saved on the phone. Android shows a microphone indicator, so capture is not invisible.</p>
  </div>
  <div class="mini">
    <div class="mi" style="color:#f8d792;">&#9635;</div>
    <h4>Guardian reply &amp; retries</h4>
    <p>Failed SMS are retried on the other SIM every 30 s. A &ldquo;YODHAV ACK&rdquo; reply confirms help is coming, with one soft vibration and no sound.</p>
  </div>
</div>
"""

CHANNELS = """
<div class="console" style="padding:1.15rem 1.2rem;">
  <div class="console-row">
    <span class="k"><span class="dot on"></span> Normal signal</span>
    <span class="v">SMS delivered; no internet needed</span>
  </div>
  <div class="console-row">
    <span class="k"><span class="dot" style="background:#f6c453;box-shadow:0 0 10px #f6c453;"></span> First SMS fails</span>
    <span class="v">Retried on the other SIM</span>
  </div>
  <div class="console-row">
    <span class="k"><span class="dot off"></span> No service / balance</span>
    <span class="v">Retries every 30 s, up to 24 times</span>
  </div>
  <div class="console-row">
    <span class="k"><span class="dot on"></span> Delivery result</span>
    <span class="v">Shown in the phone's notification</span>
  </div>
</div>
"""

CTA = """
<div class="cta">
  <div class="cta-orb"></div>
  <div class="eyebrow" style="justify-content:center;color:#f8d792;">Yodhav &middot; Dual-mode safety</div>
  <div class="quote">&ldquo;Silent help. Safer communities.&rdquo;</div>
  <p>Immediate emergency support, with a trusted guardian alerted and ready to respond &mdash;
     designed to be tested with Kerala Police, the Excise Department and the Vimukthi anti-drug mission.</p>
</div>
"""


DEMO_VIDEO = Path(__file__).resolve().parent.parent / "Yodhav_Demo_Video_VO.mp4"
STORY_VIDEO = Path(__file__).resolve().parent.parent / "Yodhav_Story_Video.mp4"


def render() -> None:
    ui.raw(HERO)

    left, right = st.columns([1, 1], vertical_alignment="center")
    with left:
        st.button(
            "Activate Emergency Mode",
            type="primary",
            width="stretch",
            on_click=ui.go,
            args=("Emergency Mode",),
        )
    with right:
        st.button(
            "See the Guardian side",
            width="stretch",
            on_click=ui.go,
            args=("Guardian Mode",),
        )
    st.caption("Interactive concept prototype — all alerts and reports on this site are simulations. In a real emergency, call 112.")

    ui.ticker()
    st.html(STATS)

    if DEMO_VIDEO.exists() or STORY_VIDEO.exists():
        ui.sec(
            "Watch the demo",
            "Yodhav in a story, and how it works",
            "A 77-second story, and a narrated, cartoon-style walk-through of about 4 minutes, including how a guardian is alerted. The pages in the sidebar let you try the flow yourself.",
        )
        _, middle, _ = st.columns([1, 3, 1])
        with middle:
            tabs = st.tabs(["The story (77 s)", "How it works (4 min)"])
            with tabs[0]:
                if STORY_VIDEO.exists():
                    st.video(str(STORY_VIDEO))
            with tabs[1]:
                if DEMO_VIDEO.exists():
                    st.video(str(DEMO_VIDEO))

    ui.sec(
        "01 &mdash; The problem",
        "The gap between fear and help",
        "A helpline works when a person can safely open a chat and type. An emergency often removes exactly that ability.",
    )
    left, right = st.columns([1.08, 0.92], gap="medium")
    with left:
        st.html(GAP_QUOTE)
    with right:
        st.html(GAP_CARDS)

    ui.sec(
        "02 &mdash; The solution",
        "Two modes, one mission",
        "The Yodhav Smart Dual-Mode Safety System combines an emergency trigger with a guardian alert in a single app.",
    )
    st.html(MODES)
    left, right = st.columns(2, gap="medium")
    with left:
        st.button(
            "Open Emergency Mode",
            type="primary",
            width="stretch",
            on_click=ui.go,
            args=("Emergency Mode",),
        )
    with right:
        st.button(
            "Open Guardian Mode",
            width="stretch",
            on_click=ui.go,
            args=("Guardian Mode",),
        )

    ui.sec(
        "03 &mdash; Emergency flow",
        "From a shake to real help",
        "Four steps, ten seconds, no need to touch the screen.",
    )
    st.html(STEPS)

    ui.sec(
        "04 &mdash; What an alert carries",
        "Useful to responders, controlled by the user",
        "Nothing is shared without prior setup and permission. Guardians and PIN are chosen in advance.",
    )
    left, right = st.columns([1.05, 0.95], gap="medium")
    with left:
        st.html(ALERT_ITEMS)
    with right:
        st.html(
            '<div class="glass" style="padding:1.15rem 1.25rem;">'
            '<div class="panel-title" style="margin-bottom:.75rem;">'
            '<span class="pt-ico">&#9788;</span> When there is no internet</div>'
            '<p style="color:#93a3bd;font-size:.84rem;line-height:1.65;margin:0 0 .85rem;">'
            "The app does not depend on mobile data. It sends plain SMS, tries the other SIM "
            "when one fails, and keeps retrying until a message goes through.</p>"
            + CHANNELS
            + "</div>"
        )

    ui.sec(
        "05 &mdash; Responsible by design",
        "Alerts go only to the guardians you chose",
        "The user picks the guardians and a PIN in advance. Nothing is uploaded: the app has no internet permission, and personal data is handled securely and according to law.",
        tone="teal",
    )
    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        st.html(
            '<div class="mini"><div class="mi" style="color:#8bf0e1;">&#9878;</div>'
            "<h4>Chosen guardians only</h4><p>Alerts go by SMS to the numbers the user saved, "
            "never to the public.</p></div>"
        )
    with c2:
        st.html(
            '<div class="mini"><div class="mi" style="color:#a9e1ff;">&#9737;</div>'
            "<h4>Alarm is the guardian&rsquo;s choice</h4><p>A teacher in class can keep vibration only. "
            "Test alerts are marked TEST and never ring.</p></div>"
        )
    with c3:
        st.html(
            '<div class="mini"><div class="mi" style="color:#f8d792;">&#9888;</div>'
            "<h4>Stop with a PIN</h4><p>A cancel window prevents false alarms, and only the owner&rsquo;s "
            "PIN can end live alerts.</p></div>"
        )
    st.button(
        "Read the safety and privacy principles",
        width="stretch",
        on_click=ui.go,
        args=("Safety & Privacy",),
    )

    st.html(CTA)
