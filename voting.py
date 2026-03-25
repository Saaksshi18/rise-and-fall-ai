"""
Three voting mechanics:

1. Rise Challenge   — top Worker challenges the weakest Ruler
2. Ruler Council    — Rulers vote one of their own down to the Basement
3. Elimination Vote — everyone votes; most-voted contestant leaves the show
"""
import numpy as np
from collections import Counter


# ─────────────────────────────────────────────────────────────────────────────
# 1. RISE CHALLENGE
# ─────────────────────────────────────────────────────────────────────────────
def run_rise_challenge(top_worker, rulers: list, alliances) -> dict:
    """
    The top-performing Worker challenges the weakest Ruler for their seat.
    Success probability driven by challenger's influence vs defender's influence
    + the support the Ruler gets from fellow Rulers.
    """
    if not rulers or top_worker is None:
        return {"attempted": False}

    # Target = Ruler with lowest influence (most vulnerable)
    target = min(rulers, key=lambda r: r.influence)

    # Challenger strength
    ch_strength = (
        top_worker.influence   * 0.40
        + top_worker.work_ethic * 0.25
        + top_worker.ambition   * 0.20
        + top_worker.charisma   * 0.15
    )
    # Defender strength (their own + peer support)
    peer_support = np.mean([
        alliances.matrix[r.idx][target.idx]
        for r in rulers if r.idx != target.idx
    ]) if len(rulers) > 1 else 0.0

    def_strength = target.influence * 0.55 + peer_support * 0.45

    prob = float(np.clip(ch_strength / (ch_strength + def_strength + 1e-9), 0.15, 0.85))
    prob += np.random.uniform(-0.08, 0.08)
    success = np.random.random() < prob

    return {
        "attempted":  True,
        "challenger": top_worker,
        "target":     target,
        "success":    success,
        "prob":       round(prob, 3),
    }


# ─────────────────────────────────────────────────────────────────────────────
# 2. RULER COUNCIL VOTE
# ─────────────────────────────────────────────────────────────────────────────
def run_ruler_council(rulers: list, alliances) -> dict:
    """
    Rulers vote amongst themselves.  The one with the most votes
    is cast down to the Basement.
    Ties are broken randomly.
    """
    if len(rulers) < 2:
        return {"votes": {}, "fallen": None, "vote_log": {}}

    vote_counts = Counter()
    vote_log: dict[str, str] = {}

    for voter in rulers:
        candidates = [r for r in rulers if r.idx != voter.idx]
        target_idx = voter.decide_vote(candidates, alliances)
        target     = next((r for r in rulers if r.idx == target_idx), None)
        if target:
            vote_counts[target.name] += 1
            vote_log[voter.name]      = target.name

    if not vote_counts:
        return {"votes": {}, "fallen": None, "vote_log": {}}

    # Resolve tie randomly
    max_votes = max(vote_counts.values())
    tied      = [name for name, v in vote_counts.items() if v == max_votes]
    fallen_name = np.random.choice(tied)
    fallen      = next((r for r in rulers if r.name == fallen_name), None)

    return {
        "votes":    dict(vote_counts),
        "fallen":   fallen,
        "vote_log": vote_log,
    }


# ─────────────────────────────────────────────────────────────────────────────
# 3. ELIMINATION VOTE
# ─────────────────────────────────────────────────────────────────────────────
def run_elimination_vote(contestants: list, alliances) -> dict:
    """
    All active contestants vote.
    Rulers carry double weight (they control the show).
    Most-voted contestant is eliminated permanently.
    """
    active      = [c for c in contestants if not c.eliminated]
    vote_counts = Counter()
    vote_log: dict[str, str] = {}

    for voter in active:
        candidates = [c for c in active if c.idx != voter.idx]
        target_idx = voter.decide_vote(candidates, alliances)
        target     = next((c for c in active if c.idx == target_idx), None)
        if target:
            weight               = 2 if voter.is_ruler else 1
            vote_counts[target.name] += weight
            vote_log[voter.name]      = target.name

    if not vote_counts:
        return {"votes": {}, "eliminated": None, "vote_log": {}}

    max_votes = max(vote_counts.values())
    tied      = [name for name, v in vote_counts.items() if v == max_votes]
    elim_name = np.random.choice(tied)
    eliminated = next((c for c in active if c.name == elim_name), None)

    return {
        "votes":     dict(vote_counts),
        "eliminated": eliminated,
        "vote_log":   vote_log,
    }