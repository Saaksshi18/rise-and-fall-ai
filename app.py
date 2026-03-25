# """
# Rise & Fall — AI Social Experiment Reality Show Simulator
# ══════════════════════════════════════════════════════════
# 16 contestants  |  Rulers (Penthouse) vs Workers (Basement)
# Utility-based AI agents  |  Numbered rounds  |  Eliminations  |  Winner declared
# """
# import streamlit as st
# from game_state import GameState
# from events     import run_round
# from charts     import (
#     tower_chart, prize_gauge, prize_history_chart,
#     influence_chart, voting_chart, effort_chart, alliance_graph,
# )
# from config import TOTAL_ROUNDS, ELIMINATION_ROUNDS, PALETTE, NUM_CONTESTANTS

# # ── Page config ───────────────────────────────────────────────────────────────
# st.set_page_config(
#     page_title="Rise & Fall · AI Reality Show",
#     page_icon="🏙️",
#     layout="wide",
# )

# # ── CSS ───────────────────────────────────────────────────────────────────────
# st.markdown("""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=Space+Mono:wght@400;700&display=swap');

# [data-testid="stAppViewContainer"] {
#     background:
#         radial-gradient(ellipse at 20% 0%,  rgba(180,140,20,0.12) 0%, transparent 55%),
#         radial-gradient(ellipse at 80% 100%, rgba(30,80,120,0.18) 0%, transparent 55%),
#         linear-gradient(160deg, #080812 0%, #0e0e20 50%, #080c14 100%);
# }
# [data-testid="stHeader"]         { background: transparent; }
# [data-testid="stSidebar"]        { background: rgba(255,255,255,0.03); border-right: 1px solid rgba(255,255,255,0.06); }
# section[data-testid="stSidebarContent"] { padding-top: 1.5rem; }

# h1, h2, h3 {
#     font-family: 'Playfair Display', serif !important;
#     color: #E8D9A0 !important;
#     letter-spacing: 0.02em;
# }
# p, li, span, label { font-family: 'Space Mono', monospace !important; font-size: 0.82rem; }

# /* Metrics */
# div[data-testid="metric-container"] {
#     background: rgba(255,255,255,0.04);
#     border: 1px solid rgba(255,255,255,0.09);
#     border-radius: 10px;
#     padding: 12px 18px;
# }
# div[data-testid="metric-container"] label {
#     color: #ffffff !important;
#     font-size: 0.7rem !important;
#     text-transform: uppercase;
#     letter-spacing: 0.1em;
# }
# div[data-testid="metric-container"] [data-testid="stMetricValue"] {
#     font-family: 'Playfair Display', serif !important;
#     font-size: 1.7rem !important;
#     color: #ffffff !important;
# }

# /* Round banner */
# .round-banner {
#     text-align: center;
#     font-family: 'Playfair Display', serif;
#     font-size: 2.4rem;
#     font-weight: 900;
#     color: #FFD700;
#     letter-spacing: 0.12em;
#     text-shadow: 0 0 40px rgba(255,215,0,0.35);
#     padding: 6px 0 2px;
# }
# .round-sub {
#     text-align: center;
#     font-family: 'Space Mono', monospace;
#     font-size: 0.75rem;
#     color: rgba(255,255,255,0.35);
#     letter-spacing: 0.25em;
#     text-transform: uppercase;
#     margin-bottom: 8px;
# }

# /* Event log */
# .event-box {
#     background: rgba(255,255,255,0.03);
#     border: 1px solid rgba(255,255,255,0.07);
#     border-radius: 10px;
#     padding: 14px 18px;
#     max-height: 320px;
#     overflow-y: auto;
# }
# .ev-line {
#     font-family: 'Space Mono', monospace;
#     font-size: 0.80rem;
#     color: rgba(255,255,255,0.82);
#     padding: 5px 0;
#     border-bottom: 1px solid rgba(255,255,255,0.05);
#     line-height: 1.55;
# }
# .ev-line:last-child { border-bottom: none; }

# /* Role badge */
# .badge-ruler  { background:#7B5C00; color:#FFD700; border-radius:6px; padding:2px 8px; font-size:0.72rem; font-weight:700; }
# .badge-worker { background:#0c3a3a; color:#4ECDC4; border-radius:6px; padding:2px 8px; font-size:0.72rem; font-weight:700; }
# .badge-elim   { background:#3a0c0c; color:#E74C3C; border-radius:6px; padding:2px 8px; font-size:0.72rem; font-weight:700; }

# /* Contestant card */
# .c-card {
#     background: rgba(255,255,255,0.04);
#     border: 1px solid rgba(255,255,255,0.08);
#     border-radius: 10px;
#     padding: 10px 14px;
#     margin-bottom: 7px;
#     transition: border-color 0.2s;
# }
# .c-card.ruler  { border-left: 3px solid #FFD700; }
# .c-card.worker { border-left: 3px solid #4ECDC4; }
# .c-card.elim   { opacity: 0.38; border-left: 3px solid #E74C3C; }
# .c-name { font-family:'Playfair Display',serif; font-size:0.95rem; color:#eee; }
# .c-attr { font-family:'Space Mono',monospace; font-size:0.70rem; color:#888; }

# /* Elimination & winner banners */
# .elim-flash {
#     background: linear-gradient(90deg, rgba(139,0,0,0.6), rgba(231,76,60,0.25));
#     border: 1px solid #E74C3C;
#     border-radius: 10px;
#     padding: 14px 20px;
#     color: #fff;
#     font-family: 'Playfair Display', serif;
#     font-size: 1.15rem;
#     margin: 8px 0;
# }
# .winner-splash {
#     background: linear-gradient(135deg, rgba(120,90,0,0.6) 0%, rgba(255,215,0,0.12) 100%);
#     border: 2px solid #FFD700;
#     border-radius: 16px;
#     padding: 28px 36px;
#     text-align: center;
#     margin: 16px 0;
# }
# .winner-name  { font-family:'Playfair Display',serif; font-size:2.8rem; color:#FFD700; font-weight:900; }
# .winner-prize { font-family:'Space Mono',monospace; font-size:1rem; color:rgba(255,255,255,0.75); margin-top:8px; }

# /* Section divider */
# .sec-divider { border-top: 1px solid rgba(255,255,255,0.08); margin: 18px 0 10px; }

# /* Resentment bar color override */
# </style>
# """, unsafe_allow_html=True)


# # ── Session state init ────────────────────────────────────────────────────────
# def init():
#     st.session_state.gs         = GameState()
#     st.session_state.last_log   = None
#     st.session_state.show_over  = False

# if "gs" not in st.session_state:
#     init()

# gs       = st.session_state.gs
# cur_round = gs.round
# show_over = gs.game_over


# # ── SIDEBAR — Controls & AI explainer ────────────────────────────────────────
# with st.sidebar:
#     st.markdown("### 🎬 Rise & Fall")
#     st.markdown(
#         "<span style='font-size:0.75rem;color:#888;font-family:Space Mono'>AI Social Experiment Simulator</span>",
#         unsafe_allow_html=True,
#     )
#     st.markdown("---")

#     run_clicked = st.button(
#         f"▶  Run Round {cur_round + 1}",
#         disabled=show_over,
#         use_container_width=True,
#     )
#     if st.button("🔄  New Show", use_container_width=True):
#         init()
#         st.rerun()

#     st.markdown("---")
#     st.markdown("**Round Schedule**")
#     for r in range(1, TOTAL_ROUNDS + 1):
#         done  = r <= cur_round
#         is_e  = r in ELIMINATION_ROUNDS
#         tick  = "✅" if done else ("⚠️" if is_e else "○")
#         label = f"Rd {r:02d}" + (" — ELIMINATION" if is_e else "") + (" — FINALE" if r == TOTAL_ROUNDS else "")
#         colour = "#E74C3C" if (is_e and not done) else ("#888" if not done else "#4ECDC4")
#         st.markdown(
#             f"<span style='font-size:0.72rem;color:{colour};font-family:Space Mono'>{tick} {label}</span>",
#             unsafe_allow_html=True,
#         )

#     st.markdown("---")
#     with st.expander("🤖 AI Algorithm"):
#         st.markdown("""
# **Utility-Based Agents**

# Every contestant is a rational AI agent with six fixed traits:
# `ambition`, `work_ethic`, `loyalty`, `charisma`, `cunning`, `greed`

# These drive three decisions each round:

# **As Worker — Work Effort:**
# ```
# effort = 0.45×work_ethic
#        + 0.35×ambition
#        − 0.30×resentment
#        + noise
# ```

# **As Ruler — Management Style:**
# ```
# harshness = 0.40×greed
#           + 0.25×(1−loyalty)
#           + 0.20×cunning
#           − 0.15×charisma
#           + noise
# → harsh / neutral / fair
# ```

# **Voting:**
# ```
# threat(target) = influence
#                + role_bonus (if Ruler)
#                − loyalty × alliance
#                + noise
# → vote for max-threat target
# ```

# Noise models imperfect information — agents don't know everyone's true strength.
#         """)


# # ── RUN ROUND LOGIC ───────────────────────────────────────────────────────────
# if run_clicked and not show_over:
#     log = run_round(gs)
#     st.session_state.last_log = log
#     st.session_state.show_over = gs.game_over
#     st.rerun()


# # ── WINNER SPLASH ─────────────────────────────────────────────────────────────
# if gs.game_over and gs.winner:
#     w = gs.winner
#     st.markdown(
#         f'<div class="winner-splash">'
#         f'<div class="winner-name">🏆 {w.name.upper()} 🏆</div>'
#         f'<div class="winner-prize">WINNER OF RISE & FALL</div>'
#         f'<div class="winner-prize">Final Influence: {w.influence:.3f}'
#         f' &nbsp;|&nbsp; Prize Pool: £{gs.prize_pool:,}</div>'
#         f'</div>',
#         unsafe_allow_html=True,
#     )


# # ── HEADER ROW ────────────────────────────────────────────────────────────────
# if cur_round > 0:
#     st.markdown(f'<div class="round-banner">ROUND  {cur_round}</div>', unsafe_allow_html=True)
#     st.markdown(
#         f'<div class="round-sub">'
#         f'{"⚠️ ELIMINATION ROUND" if cur_round in ELIMINATION_ROUNDS else ""}'
#         f'{"🏁 FINALE" if cur_round == TOTAL_ROUNDS else ""}'
#         f'</div>',
#         unsafe_allow_html=True,
#     )
# else:
#     st.markdown('<div class="round-banner">RISE  &amp;  FALL</div>', unsafe_allow_html=True)
#     st.markdown('<div class="round-sub">press Run Round 1 to begin</div>', unsafe_allow_html=True)

# st.markdown('<div class="sec-divider"></div>', unsafe_allow_html=True)

# # ── METRICS ───────────────────────────────────────────────────────────────────
# m1, m2, m3, m4, m5 = st.columns(5)
# m1.metric("🎬 Round",      f"{cur_round} / {TOTAL_ROUNDS}")
# m2.metric("👑 Rulers",     len(gs.rulers))
# m3.metric("⛏️ Workers",    len(gs.workers))
# m4.metric("💀 Eliminated", len(gs.eliminated_at))
# m5.metric("💰 Prize Pool", f"£{gs.prize_pool:,}")


# # ── ELIMINATION BANNERS ───────────────────────────────────────────────────────
# last_log = st.session_state.last_log
# if last_log:
#     for name, rd in gs.eliminated_at.items():
#         if rd == cur_round:
#             st.markdown(
#                 f'<div class="elim-flash">💀  <b>{name}</b> has been ELIMINATED '
#                 f'at the end of Round {rd}.</div>',
#                 unsafe_allow_html=True,
#             )


# # ── TOWER + PRIZE GAUGE ───────────────────────────────────────────────────────
# tower_col, gauge_col = st.columns([3, 1])
# with tower_col:
#     st.markdown("#### The Tower")
#     st.plotly_chart(tower_chart(gs.contestants), use_container_width=True)
# with gauge_col:
#     st.plotly_chart(prize_gauge(gs.prize_pool), use_container_width=True)
#     st.plotly_chart(prize_history_chart(gs.prize_history), use_container_width=True)


# # ── ROUND EVENT LOG ───────────────────────────────────────────────────────────
# if last_log:
#     st.markdown('<div class="sec-divider"></div>', unsafe_allow_html=True)
#     st.markdown(f"#### 📋 Round {last_log['round']} — Events")
#     lines_html = "".join(
#         f'<div class="ev-line">{line}</div>'
#         for line in last_log["events"]
#     )
#     st.markdown(f'<div class="event-box">{lines_html}</div>', unsafe_allow_html=True)

#     # Task detail columns
#     t_col, e_col, c_col = st.columns(3)
#     with t_col:
#         st.plotly_chart(
#             effort_chart(last_log["task"].get("worker_efforts", {})),
#             use_container_width=True,
#         )
#     with e_col:
#         elim_votes = last_log.get("elimination", {}).get("votes", {})
#         st.plotly_chart(
#             voting_chart(elim_votes, "💀 Elimination Votes"),
#             use_container_width=True,
#         )
#     with c_col:
#         council_votes = last_log.get("council", {}).get("votes", {})
#         st.plotly_chart(
#             voting_chart(council_votes, "🗳️ Ruler Council Votes"),
#             use_container_width=True,
#         )


# # ── INFLUENCE TRAJECTORY ──────────────────────────────────────────────────────
# if any(c.influence_history for c in gs.contestants):
#     st.markdown('<div class="sec-divider"></div>', unsafe_allow_html=True)
#     st.plotly_chart(
#         influence_chart(gs.contestants, gs.eliminated_at),
#         use_container_width=True,
#     )


# # ── ALLIANCE NETWORK ──────────────────────────────────────────────────────────
# st.markdown('<div class="sec-divider"></div>', unsafe_allow_html=True)
# st.plotly_chart(
#     alliance_graph(gs.contestants, gs.alliances.matrix, set(gs.eliminated_at.keys())),
#     use_container_width=True,
# )


# # ── CONTESTANT CARDS ──────────────────────────────────────────────────────────
# st.markdown('<div class="sec-divider"></div>', unsafe_allow_html=True)
# st.markdown("#### 🧍 Contestant Profiles")

# # Sort: Rulers first, then Workers, then Eliminated
# def sort_key(c):
#     if c.eliminated: return 2
#     if c.is_ruler:   return 0
#     return 1

# sorted_cs = sorted(gs.contestants, key=sort_key)

# cols_per_row = 4
# rows = [sorted_cs[i:i+cols_per_row] for i in range(0, len(sorted_cs), cols_per_row)]

# for row in rows:
#     cols = st.columns(cols_per_row)
#     for col, c in zip(cols, row):
#         with col:
#             card_cls = "elim" if c.eliminated else ("ruler" if c.is_ruler else "worker")
#             role_badge = (
#                 '<span class="badge-elim">ELIMINATED</span>' if c.eliminated else
#                 ('<span class="badge-ruler">👑 RULER</span>' if c.is_ruler else
#                  '<span class="badge-worker">⛏️ WORKER</span>')
#             )
#             ally_str = round(gs.alliances.strength(c.idx), 2)
#             st.markdown(
#                 f'<div class="c-card {card_cls}">'
#                 f'<div class="c-name">{c.name}</div>'
#                 f'<div style="margin:4px 0">{role_badge}</div>'
#                 f'<div class="c-attr">'
#                 f'Influence: {c.influence:.3f} &nbsp;|&nbsp; '
#                 f'Alliances: {ally_str}<br>'
#                 f'Ambition: {c.ambition:.2f} &nbsp;Charisma: {c.charisma:.2f}<br>'
#                 f'WorkEthic: {c.work_ethic:.2f} &nbsp;Cunning: {c.cunning:.2f}<br>'
#                 f'Resentment: {c.resentment:.2f}'
#                 f'</div>'
#                 f'</div>',
#                 unsafe_allow_html=True,
#             )
#             if not c.eliminated and c.influence_history:
#                 # Mini sparkline using st.progress for influence
#                 st.progress(float(c.influence), text=f"Influence {c.influence:.2f}")
#             if not c.eliminated:
#                 st.progress(float(c.resentment),
#                             text=f"Resentment {c.resentment:.2f}")


# # ── CALL TO ACTION (pre-game) ─────────────────────────────────────────────────
# if cur_round == 0:
#     st.markdown('<div class="sec-divider"></div>', unsafe_allow_html=True)
#     st.info(
#         "**Ready?** Press **▶ Run Round 1** in the sidebar to start the show.\n\n"
#         "16 contestants.  4 Rulers in the Penthouse.  12 Workers in the Basement.  "
#         "Elimination rounds at 4, 7 and 10.  Winner declared at Round 12.",
#     )


"""
Rise & Fall — AI Social Experiment Reality Show Simulator
══════════════════════════════════════════════════════════
16 contestants  |  Rulers (Penthouse) vs Workers (Basement)
Utility-based AI agents  |  Numbered rounds  |  Eliminations  |  Winner declared
"""
import streamlit as st
from game_state import GameState
from events     import run_round
from charts     import (
    tower_chart, prize_gauge, prize_history_chart,
    influence_chart, voting_chart, effort_chart, alliance_graph,
)
from config import TOTAL_ROUNDS, ELIMINATION_ROUNDS, PALETTE, NUM_CONTESTANTS

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Rise & Fall · AI Reality Show",
    page_icon="🏙️",
    layout="wide",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=Space+Mono:wght@400;700&display=swap');

[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse at 20% 0%,  rgba(180,140,20,0.12) 0%, transparent 55%),
        radial-gradient(ellipse at 80% 100%, rgba(30,80,120,0.18) 0%, transparent 55%),
        linear-gradient(160deg, #080812 0%, #0e0e20 50%, #080c14 100%);
}
[data-testid="stHeader"]         { background: transparent; }
[data-testid="stSidebar"]        { background: rgba(255,255,255,0.03); border-right: 1px solid rgba(255,255,255,0.06); }
section[data-testid="stSidebarContent"] { padding-top: 1.5rem; }

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #E8D9A0 !important;
    letter-spacing: 0.02em;
}
p, li, span, label { font-family: 'Space Mono', monospace !important; font-size: 0.82rem; }

/* Metrics */
div[data-testid="metric-container"] {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 10px;
    padding: 12px 18px;
}
div[data-testid="metric-container"] * {
    color: #ffffff !important;
}
div[data-testid="metric-container"] [data-testid="stMetricValue"],
div[data-testid="metric-container"] [data-testid="stMetricValue"] * {
    font-family: 'Playfair Display', serif !important;
    font-size: 1.7rem !important;
    color: #ffffff !important;
}

/* Round banner */
.round-banner {
    text-align: center;
    font-family: 'Playfair Display', serif;
    font-size: 2.4rem;
    font-weight: 900;
    color: #FFD700;
    letter-spacing: 0.12em;
    text-shadow: 0 0 40px rgba(255,215,0,0.35);
    padding: 6px 0 2px;
}
.round-sub {
    text-align: center;
    font-family: 'Space Mono', monospace;
    font-size: 0.75rem;
    color: rgba(255,255,255,0.35);
    letter-spacing: 0.25em;
    text-transform: uppercase;
    margin-bottom: 8px;
}

/* Event log */
.event-box {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 10px;
    padding: 14px 18px;
    max-height: 320px;
    overflow-y: auto;
}
.ev-line {
    font-family: 'Space Mono', monospace;
    font-size: 0.80rem;
    color: rgba(255,255,255,0.82);
    padding: 5px 0;
    border-bottom: 1px solid rgba(255,255,255,0.05);
    line-height: 1.55;
}
.ev-line:last-child { border-bottom: none; }

/* Role badge */
.badge-ruler  { background:#7B5C00; color:#FFD700; border-radius:6px; padding:2px 8px; font-size:0.72rem; font-weight:700; }
.badge-worker { background:#0c3a3a; color:#4ECDC4; border-radius:6px; padding:2px 8px; font-size:0.72rem; font-weight:700; }
.badge-elim   { background:#3a0c0c; color:#E74C3C; border-radius:6px; padding:2px 8px; font-size:0.72rem; font-weight:700; }

/* Contestant card */
.c-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 10px;
    padding: 10px 14px;
    margin-bottom: 7px;
    transition: border-color 0.2s;
}
.c-card.ruler  { border-left: 3px solid #FFD700; }
.c-card.worker { border-left: 3px solid #4ECDC4; }
.c-card.elim   { opacity: 0.38; border-left: 3px solid #E74C3C; }
.c-name { font-family:'Playfair Display',serif; font-size:0.95rem; color:#eee; }
.c-attr { font-family:'Space Mono',monospace; font-size:0.70rem; color:#888; }

/* Elimination & winner banners */
.elim-flash {
    background: linear-gradient(90deg, rgba(139,0,0,0.6), rgba(231,76,60,0.25));
    border: 1px solid #E74C3C;
    border-radius: 10px;
    padding: 14px 20px;
    color: #fff;
    font-family: 'Playfair Display', serif;
    font-size: 1.15rem;
    margin: 8px 0;
}
.winner-splash {
    background: linear-gradient(135deg, rgba(120,90,0,0.6) 0%, rgba(255,215,0,0.12) 100%);
    border: 2px solid #FFD700;
    border-radius: 16px;
    padding: 28px 36px;
    text-align: center;
    margin: 16px 0;
}
.winner-name  { font-family:'Playfair Display',serif; font-size:2.8rem; color:#FFD700; font-weight:900; }
.winner-prize { font-family:'Space Mono',monospace; font-size:1rem; color:rgba(255,255,255,0.75); margin-top:8px; }

/* Section divider */
.sec-divider { border-top: 1px solid rgba(255,255,255,0.08); margin: 18px 0 10px; }

/* Resentment bar color override */
</style>
""", unsafe_allow_html=True)


# ── Session state init ────────────────────────────────────────────────────────
def init():
    st.session_state.gs         = GameState()
    st.session_state.last_log   = None
    st.session_state.show_over  = False

if "gs" not in st.session_state:
    init()

gs       = st.session_state.gs
cur_round = gs.round
show_over = gs.game_over


# ── SIDEBAR — Controls & AI explainer ────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🎬 Rise & Fall")
    st.markdown(
        "<span style='font-size:0.75rem;color:#888;font-family:Space Mono'>AI Social Experiment Simulator</span>",
        unsafe_allow_html=True,
    )
    st.markdown("---")

    run_clicked = st.button(
        f"▶  Run Round {cur_round + 1}",
        disabled=show_over,
        use_container_width=True,
    )
    if st.button("🔄  New Show", use_container_width=True):
        init()
        st.rerun()

    st.markdown("---")
    st.markdown("**Round Schedule**")
    for r in range(1, TOTAL_ROUNDS + 1):
        done  = r <= cur_round
        is_e  = r in ELIMINATION_ROUNDS
        tick  = "✅" if done else ("⚠️" if is_e else "○")
        label = f"Rd {r:02d}" + (" — ELIMINATION" if is_e else "") + (" — FINALE" if r == TOTAL_ROUNDS else "")
        colour = "#E74C3C" if (is_e and not done) else ("#888" if not done else "#4ECDC4")
        st.markdown(
            f"<span style='font-size:0.72rem;color:{colour};font-family:Space Mono'>{tick} {label}</span>",
            unsafe_allow_html=True,
        )

    st.markdown("---")
    with st.expander("🤖 AI Algorithm"):
        st.markdown("""
**Utility-Based Agents**

Every contestant is a rational AI agent with six fixed traits:
`ambition`, `work_ethic`, `loyalty`, `charisma`, `cunning`, `greed`

These drive three decisions each round:

**As Worker — Work Effort:**
```
effort = 0.45×work_ethic
       + 0.35×ambition
       − 0.30×resentment
       + noise
```

**As Ruler — Management Style:**
```
harshness = 0.40×greed
          + 0.25×(1−loyalty)
          + 0.20×cunning
          − 0.15×charisma
          + noise
→ harsh / neutral / fair
```

**Voting:**
```
threat(target) = influence
               + role_bonus (if Ruler)
               − loyalty × alliance
               + noise
→ vote for max-threat target
```

Noise models imperfect information — agents don't know everyone's true strength.
        """)


# ── RUN ROUND LOGIC ───────────────────────────────────────────────────────────
if run_clicked and not show_over:
    log = run_round(gs)
    st.session_state.last_log = log
    st.session_state.show_over = gs.game_over
    st.rerun()


# ── WINNER SPLASH ─────────────────────────────────────────────────────────────
if gs.game_over and gs.winner:
    w = gs.winner
    st.markdown(
        f'<div class="winner-splash">'
        f'<div class="winner-name">🏆 {w.name.upper()} 🏆</div>'
        f'<div class="winner-prize">WINNER OF RISE & FALL</div>'
        f'<div class="winner-prize">Final Influence: {w.influence:.3f}'
        f' &nbsp;|&nbsp; Prize Pool: £{gs.prize_pool:,}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


# ── HEADER ROW ────────────────────────────────────────────────────────────────
if cur_round > 0:
    st.markdown(f'<div class="round-banner">ROUND  {cur_round}</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="round-sub">'
        f'{"⚠️ ELIMINATION ROUND" if cur_round in ELIMINATION_ROUNDS else ""}'
        f'{"🏁 FINALE" if cur_round == TOTAL_ROUNDS else ""}'
        f'</div>',
        unsafe_allow_html=True,
    )
else:
    st.markdown('<div class="round-banner">RISE  &amp;  FALL</div>', unsafe_allow_html=True)
    st.markdown('<div class="round-sub">press Run Round 1 to begin</div>', unsafe_allow_html=True)

st.markdown('<div class="sec-divider"></div>', unsafe_allow_html=True)

# ── METRICS ───────────────────────────────────────────────────────────────────
m1, m2, m3, m4, m5 = st.columns(5)
m1.metric("🎬 Round",      f"{cur_round} / {TOTAL_ROUNDS}")
m2.metric("👑 Rulers",     len(gs.rulers))
m3.metric("⛏️ Workers",    len(gs.workers))
m4.metric("💀 Eliminated", len(gs.eliminated_at))
m5.metric("💰 Prize Pool", f"£{gs.prize_pool:,}")


# ── ELIMINATION BANNERS ───────────────────────────────────────────────────────
last_log = st.session_state.last_log
if last_log:
    for name, rd in gs.eliminated_at.items():
        if rd == cur_round:
            st.markdown(
                f'<div class="elim-flash">💀  <b>{name}</b> has been ELIMINATED '
                f'at the end of Round {rd}.</div>',
                unsafe_allow_html=True,
            )


# ── TOWER + PRIZE GAUGE ───────────────────────────────────────────────────────
tower_col, gauge_col = st.columns([3, 1])
with tower_col:
    st.markdown("#### The Tower")
    st.plotly_chart(tower_chart(gs.contestants), use_container_width=True)
with gauge_col:
    st.plotly_chart(prize_gauge(gs.prize_pool), use_container_width=True)
    st.plotly_chart(prize_history_chart(gs.prize_history), use_container_width=True)


# ── ROUND EVENT LOG ───────────────────────────────────────────────────────────
if last_log:
    st.markdown('<div class="sec-divider"></div>', unsafe_allow_html=True)
    st.markdown(f"#### 📋 Round {last_log['round']} — Events")
    lines_html = "".join(
        f'<div class="ev-line">{line}</div>'
        for line in last_log["events"]
    )
    st.markdown(f'<div class="event-box">{lines_html}</div>', unsafe_allow_html=True)

    # Task detail columns
    t_col, e_col, c_col = st.columns(3)
    with t_col:
        st.plotly_chart(
            effort_chart(last_log["task"].get("worker_efforts", {})),
            use_container_width=True,
        )
    with e_col:
        elim_votes = last_log.get("elimination", {}).get("votes", {})
        st.plotly_chart(
            voting_chart(elim_votes, "💀 Elimination Votes"),
            use_container_width=True,
        )
    with c_col:
        council_votes = last_log.get("council", {}).get("votes", {})
        st.plotly_chart(
            voting_chart(council_votes, "🗳️ Ruler Council Votes"),
            use_container_width=True,
        )


# ── INFLUENCE TRAJECTORY ──────────────────────────────────────────────────────
if any(c.influence_history for c in gs.contestants):
    st.markdown('<div class="sec-divider"></div>', unsafe_allow_html=True)
    st.plotly_chart(
        influence_chart(gs.contestants, gs.eliminated_at),
        use_container_width=True,
    )


# ── ALLIANCE NETWORK ──────────────────────────────────────────────────────────
st.markdown('<div class="sec-divider"></div>', unsafe_allow_html=True)
st.plotly_chart(
    alliance_graph(gs.contestants, gs.alliances.matrix, set(gs.eliminated_at.keys())),
    use_container_width=True,
)


# ── CONTESTANT CARDS ──────────────────────────────────────────────────────────
st.markdown('<div class="sec-divider"></div>', unsafe_allow_html=True)
st.markdown("#### 🧍 Contestant Profiles")

# Sort: Rulers first, then Workers, then Eliminated
def sort_key(c):
    if c.eliminated: return 2
    if c.is_ruler:   return 0
    return 1

sorted_cs = sorted(gs.contestants, key=sort_key)

cols_per_row = 4
rows = [sorted_cs[i:i+cols_per_row] for i in range(0, len(sorted_cs), cols_per_row)]

for row in rows:
    cols = st.columns(cols_per_row)
    for col, c in zip(cols, row):
        with col:
            card_cls = "elim" if c.eliminated else ("ruler" if c.is_ruler else "worker")
            role_badge = (
                '<span class="badge-elim">ELIMINATED</span>' if c.eliminated else
                ('<span class="badge-ruler">👑 RULER</span>' if c.is_ruler else
                 '<span class="badge-worker">⛏️ WORKER</span>')
            )
            ally_str = round(gs.alliances.strength(c.idx), 2)
            st.markdown(
                f'<div class="c-card {card_cls}">'
                f'<div class="c-name">{c.name}</div>'
                f'<div style="margin:4px 0">{role_badge}</div>'
                f'<div class="c-attr">'
                f'Influence: {c.influence:.3f} &nbsp;|&nbsp; '
                f'Alliances: {ally_str}<br>'
                f'Ambition: {c.ambition:.2f} &nbsp;Charisma: {c.charisma:.2f}<br>'
                f'WorkEthic: {c.work_ethic:.2f} &nbsp;Cunning: {c.cunning:.2f}<br>'
                f'Resentment: {c.resentment:.2f}'
                f'</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
            if not c.eliminated and c.influence_history:
                # Mini sparkline using st.progress for influence
                st.progress(float(c.influence), text=f"Influence {c.influence:.2f}")
            if not c.eliminated:
                st.progress(float(c.resentment),
                            text=f"Resentment {c.resentment:.2f}")


# ── CALL TO ACTION (pre-game) ─────────────────────────────────────────────────
if cur_round == 0:
    st.markdown('<div class="sec-divider"></div>', unsafe_allow_html=True)
    st.info(
        "**Ready?** Press **▶ Run Round 1** in the sidebar to start the show.\n\n"
        "16 contestants.  4 Rulers in the Penthouse.  12 Workers in the Basement.  "
        "Elimination rounds at 4, 7 and 10.  Winner declared at Round 12.",
    )