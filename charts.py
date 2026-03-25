"""All Plotly charts for the Rise & Fall dashboard."""
import numpy as np
import plotly.graph_objects as go
from config import PALETTE


# ─────────────────────────────────────────────────────────────────────────────
# 1. TOWER CHART  (the show's signature visual)
# ─────────────────────────────────────────────────────────────────────────────
def tower_chart(contestants: list) -> go.Figure:
    """
    Displays the tower split: Penthouse (top) vs Basement (bottom).
    Each name is a coloured badge; eliminated contestants shown greyed.
    """
    rulers   = [c for c in contestants if c.role == "Ruler"  and not c.eliminated]
    workers  = [c for c in contestants if c.role == "Worker" and not c.eliminated]
    elim     = [c for c in contestants if c.eliminated]

    fig = go.Figure()

    # Background panels
    fig.add_shape(type="rect", x0=0, x1=10, y0=6.2, y1=12.2,
                  fillcolor="rgba(255,200,50,0.07)",
                  line=dict(color="#C9A227", width=1.5))
    fig.add_shape(type="rect", x0=0, x1=10, y0=0.2, y1=6.0,
                  fillcolor="rgba(15,25,60,0.60)",
                  line=dict(color="#334466", width=1.5))

    # Divider line (the floor/ceiling)
    fig.add_shape(type="line", x0=0, x1=10, y0=6.1, y1=6.1,
                  line=dict(color="rgba(255,255,255,0.35)", width=2, dash="dash"))

    # Zone labels
    fig.add_annotation(x=5, y=11.7, text="👑  P E N T H O U S E",
                       font=dict(size=15, color="#FFD700", family="Georgia"),
                       showarrow=False)
    fig.add_annotation(x=5, y=0.55, text="⛏️  B A S E M E N T",
                       font=dict(size=15, color="#7EC8C8", family="Georgia"),
                       showarrow=False)

    def _place(group, y_top, y_step, max_per_row=8):
        n = len(group)
        if n == 0:
            return
        per_row = min(n, max_per_row)
        for i, c in enumerate(group):
            col  = i % per_row
            row  = i // per_row
            x    = 0.8 + col * (8.4 / (per_row - 1)) if per_row > 1 else 5.0
            y    = y_top - row * y_step
            colour = PALETTE[c.idx % len(PALETTE)]
            border = "#FFD700" if c.is_ruler else colour

            fig.add_annotation(
                x=x, y=y, text=c.name,
                font=dict(size=10.5, color=colour, family="Courier New"),
                bgcolor="rgba(0,0,0,0.55)",
                bordercolor=border, borderwidth=1.5, borderpad=5,
                showarrow=False,
            )

    _place(rulers,  y_top=10.8, y_step=1.6, max_per_row=8)
    _place(workers, y_top=5.2,  y_step=1.4, max_per_row=8)

    # Eliminated row (greyed, bottom strip)
    if elim:
        fig.add_annotation(x=5, y=-0.7, text="Eliminated: " +
                           "  ".join(f"✕ {c.name}" for c in elim),
                           font=dict(size=9.5, color="#666"), showarrow=False)

    fig.update_layout(
        xaxis=dict(visible=False, range=[-0.2, 10.2]),
        yaxis=dict(visible=False, range=[-1.2, 12.4]),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=8, r=8, t=8, b=24),
        height=430,
    )
    return fig


# ─────────────────────────────────────────────────────────────────────────────
# 2. PRIZE POOL GAUGE
# ─────────────────────────────────────────────────────────────────────────────
def prize_gauge(prize_pool: int, max_prize: int = 200_000) -> go.Figure:
    pct = min(prize_pool / max_prize, 1.0)
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=prize_pool,
        number=dict(prefix="£", valueformat=",", font=dict(size=28, color="#FFD700")),
        gauge=dict(
            axis=dict(range=[0, max_prize], tickformat=",",
                      tickcolor="rgba(255,255,255,0.4)",
                      tickfont=dict(color="rgba(255,255,255,0.5)", size=9)),
            bar=dict(color="#FFD700"),
            bgcolor="rgba(255,255,255,0.05)",
            borderwidth=0,
            steps=[
                dict(range=[0,          max_prize * 0.33], color="rgba(255,100,100,0.15)"),
                dict(range=[max_prize * 0.33, max_prize * 0.66], color="rgba(255,200,50,0.10)"),
                dict(range=[max_prize * 0.66, max_prize],        color="rgba(50,200,50,0.12)"),
            ],
        ),
        title=dict(text="💰 Prize Pool", font=dict(size=14, color="#aaa")),
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#fff"),
        margin=dict(l=20, r=20, t=30, b=10),
        height=200,
    )
    return fig


# ─────────────────────────────────────────────────────────────────────────────
# 3. PRIZE POOL GROWTH OVER ROUNDS
# ─────────────────────────────────────────────────────────────────────────────
def prize_history_chart(prize_history: list[int]) -> go.Figure:
    rounds = list(range(len(prize_history)))
    fig = go.Figure(go.Scatter(
        x=rounds, y=prize_history,
        mode="lines+markers",
        fill="tozeroy",
        fillcolor="rgba(255,215,0,0.08)",
        line=dict(color="#FFD700", width=3),
        marker=dict(size=8, color="#FFD700"),
        hovertemplate="After Round %{x}<br>Prize Pool: £%{y:,}<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="💷 Prize Pool Growth", font=dict(size=15, color="#fff")),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.03)",
        font=dict(color="#fff"),
        xaxis=dict(title="Round", tickmode="linear", dtick=1,
                   gridcolor="rgba(255,255,255,0.08)"),
        yaxis=dict(title="£", tickformat=",", gridcolor="rgba(255,255,255,0.08)"),
        margin=dict(l=20, r=20, t=45, b=40),
        height=240,
    )
    return fig


# ─────────────────────────────────────────────────────────────────────────────
# 4. INFLUENCE TRAJECTORY  (rise & fall lines)
# ─────────────────────────────────────────────────────────────────────────────
def influence_chart(contestants: list, eliminated_at: dict) -> go.Figure:
    fig = go.Figure()
    for c in contestants:
        if not c.influence_history:
            continue
        rounds = list(range(1, len(c.influence_history) + 1))
        col    = PALETTE[c.idx % len(PALETTE)]
        is_e   = c.name in eliminated_at
        fig.add_trace(go.Scatter(
            x=rounds, y=c.influence_history,
            mode="lines+markers",
            name=c.name + (" ✕" if is_e else ""),
            line=dict(color=col, width=2.5, dash="dot" if is_e else "solid"),
            marker=dict(size=6, color=col),
            hovertemplate=(
                f"<b>{c.name}</b><br>"
                "Round %{x}<br>Influence: %{y:.3f}<extra></extra>"
            ),
        ))
    # Mark elimination rounds
    from config import ELIMINATION_ROUNDS
    for er in ELIMINATION_ROUNDS:
        fig.add_vline(x=er, line_width=1, line_dash="dash",
                      line_color="rgba(231,76,60,0.45)",
                      annotation_text=f"Elim R{er}", annotation_font_size=9,
                      annotation_font_color="#E74C3C")

    fig.update_layout(
        title=dict(text="📈 Influence — Rise & Fall Trajectories", font=dict(size=15, color="#fff")),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.03)",
        font=dict(color="#fff"),
        xaxis=dict(title="Round", tickmode="linear", dtick=1,
                   gridcolor="rgba(255,255,255,0.08)"),
        yaxis=dict(title="Influence", range=[0, 1.05],
                   gridcolor="rgba(255,255,255,0.08)"),
        legend=dict(bgcolor="rgba(0,0,0,0.35)", bordercolor="rgba(255,255,255,0.15)",
                    borderwidth=1, font=dict(size=10)),
        margin=dict(l=20, r=20, t=50, b=40),
        height=380,
    )
    return fig


# ─────────────────────────────────────────────────────────────────────────────
# 5. VOTING BREAKDOWN
# ─────────────────────────────────────────────────────────────────────────────
def voting_chart(vote_counts: dict, title: str = "🗳️ Votes") -> go.Figure:
    if not vote_counts:
        fig = go.Figure()
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            height=180,
            annotations=[dict(text="No vote this round", x=0.5, y=0.5,
                              xref="paper", yref="paper", showarrow=False,
                              font=dict(color="#888", size=13))],
        )
        return fig

    names  = list(vote_counts.keys())
    counts = list(vote_counts.values())
    paired = sorted(zip(counts, names), reverse=True)
    counts, names = zip(*paired)

    fig = go.Figure(go.Bar(
        x=list(names), y=list(counts),
        marker_color=["#E74C3C" if i == 0 else "#555" for i in range(len(names))],
        text=list(counts), textposition="outside",
        hovertemplate="<b>%{x}</b><br>Votes: %{y}<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text=title, font=dict(size=14, color="#fff")),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.03)",
        font=dict(color="#fff"),
        xaxis=dict(gridcolor="rgba(255,255,255,0.06)"),
        yaxis=dict(gridcolor="rgba(255,255,255,0.06)", dtick=1),
        margin=dict(l=10, r=10, t=45, b=30),
        height=220,
    )
    return fig


# ─────────────────────────────────────────────────────────────────────────────
# 6. WORKER EFFORT BAR
# ─────────────────────────────────────────────────────────────────────────────
def effort_chart(worker_efforts: dict) -> go.Figure:
    if not worker_efforts:
        return go.Figure()
    names  = list(worker_efforts.keys())
    values = list(worker_efforts.values())
    paired = sorted(zip(values, names), reverse=True)
    values, names = zip(*paired)
    colours = ["#FFD700" if v == max(values) else "#4ECDC4" for v in values]

    fig = go.Figure(go.Bar(
        x=list(names), y=list(values),
        marker_color=colours,
        text=[f"{v:.2f}" for v in values], textposition="outside",
        hovertemplate="<b>%{x}</b><br>Effort: %{y:.3f}<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="⚡ Worker Effort This Round", font=dict(size=14, color="#fff")),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.03)",
        font=dict(color="#fff"),
        xaxis=dict(gridcolor="rgba(255,255,255,0.06)"),
        yaxis=dict(range=[0, 1.15], gridcolor="rgba(255,255,255,0.06)"),
        margin=dict(l=10, r=10, t=45, b=30),
        height=220,
    )
    return fig


# ─────────────────────────────────────────────────────────────────────────────
# 7. ALLIANCE NETWORK
# ─────────────────────────────────────────────────────────────────────────────
def alliance_graph(contestants: list, matrix, eliminated_names: set) -> go.Figure:
    import networkx as nx

    active = [c for c in contestants if c.name not in eliminated_names]
    G = nx.Graph()
    for c in active:
        G.add_node(c.name)

    idx_map = {c.name: c.idx for c in contestants}
    for i, ci in enumerate(active):
        for j, cj in enumerate(active):
            if j <= i:
                continue
            w = (matrix[idx_map[ci.name]][idx_map[cj.name]] +
                 matrix[idx_map[cj.name]][idx_map[ci.name]]) / 2
            if w > 0.52:
                G.add_edge(ci.name, cj.name, weight=w)

    pos = nx.spring_layout(G, seed=99, k=1.8)

    edge_traces = []
    for e in G.edges(data=True):
        x0, y0 = pos[e[0]]
        x1, y1 = pos[e[1]]
        w = e[2].get("weight", 0.5)
        edge_traces.append(go.Scatter(
            x=[x0, x1, None], y=[y0, y1, None],
            mode="lines",
            line=dict(width=max(1, w * 5), color=f"rgba(78,205,196,{min(w, 0.9):.2f})"),
            hoverinfo="none",
        ))

    nx_list, ny_list, nt_list, nc_list = [], [], [], []
    for node in G.nodes():
        x, y   = pos[node]
        nx_list.append(x); ny_list.append(y); nt_list.append(node)
        c = next((cc for cc in contestants if cc.name == node), None)
        nc_list.append(PALETTE[c.idx % len(PALETTE)] if c else "#aaa")

    node_trace = go.Scatter(
        x=nx_list, y=ny_list, mode="markers+text",
        text=nt_list, textposition="top center",
        marker=dict(size=22, color=nc_list, line=dict(width=2, color="#fff")),
        hovertemplate="<b>%{text}</b><extra></extra>",
    )
    fig = go.Figure(data=edge_traces + [node_trace])
    fig.update_layout(
        title=dict(text="🕸️ Alliance Network (link = strength > 0.52)",
                   font=dict(size=14, color="#fff")),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.02)",
        font=dict(color="#fff"),
        showlegend=False,
        xaxis=dict(visible=False), yaxis=dict(visible=False),
        margin=dict(l=10, r=10, t=50, b=10),
        height=360,
    )
    return fig