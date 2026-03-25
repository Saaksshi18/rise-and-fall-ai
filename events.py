"""
Run a complete round of Rise & Fall:

  Phase 1 — Task:           Workers earn prize money; Rulers decide treatment
  Phase 2 — Rise Challenge: Top Worker challenges weakest Ruler
  Phase 3 — Ruler Council:  Rulers vote one of their own down
  Phase 4 — Balance:        Ensure NUM_RULERS occupants in penthouse
  Phase 5 — Elimination:    (selected rounds) everyone votes; one leaves for good
  Phase 6 — Influence:      Recalculate every contestant's influence
  Phase 7 — Finale check:   Declare winner when TOTAL_ROUNDS complete
"""
import numpy as np
from tasks   import simulate_task
from voting  import run_rise_challenge, run_ruler_council, run_elimination_vote
from config  import ELIMINATION_ROUNDS, TOTAL_ROUNDS, NUM_RULERS


def run_round(gs) -> dict:
    gs.round += 1
    log: list[str] = []

    # ── Phase 1: Task ─────────────────────────────────────────────────────────
    task = simulate_task(gs.workers, gs.rulers)
    gs.prize_pool += task["prize"]
    gs.prize_history.append(gs.prize_pool)
    log.append(
        f"💰 Workers earned £{task['prize']:,} "
        f"(team performance {task['performance']:.0%})"
    )
    # Log ruler strategies
    for ruler_name, strat in task["ruler_strategies"].items():
        emoji = {"harsh": "😈", "neutral": "😐", "fair": "😇"}[strat]
        log.append(f"  {emoji} Ruler {ruler_name} managed workers: <b>{strat.upper()}</b>")

    # ── Phase 2: Rise Challenge ───────────────────────────────────────────────
    top_worker   = task.get("top_worker")
    rise_result  = {}
    if top_worker and gs.rulers:
        rise_result = run_rise_challenge(top_worker, gs.rulers, gs.alliances)
        if rise_result.get("success"):
            risen  = rise_result["challenger"]
            fallen = rise_result["target"]
            risen.role  = "Ruler"
            fallen.role = "Worker"
            gs.alliances.cooperate(risen.idx, fallen.idx, boost=0.05)
            log.append(
                f"⬆️ <b>{risen.name}</b> ROSE to the Penthouse! "
                f"<b>{fallen.name}</b> was sent to the Basement."
            )
        elif rise_result.get("attempted"):
            challenger = rise_result["challenger"]
            target     = rise_result["target"]
            log.append(
                f"❌ <b>{challenger.name}</b> challenged <b>{target.name}</b> "
                f"but failed to rise (prob {rise_result['prob']:.0%})."
            )

    # ── Phase 3: Ruler Council vote ───────────────────────────────────────────
    council = {}
    rulers  = gs.rulers  # refresh
    if len(rulers) >= 2:
        council = run_ruler_council(rulers, gs.alliances)
        if council.get("fallen"):
            fallen = council["fallen"]
            fallen.role = "Worker"
            # Betrayal damages alliances
            for r in gs.rulers:
                gs.alliances.betray(r.idx, fallen.idx, penalty=0.07)
            log.append(
                f"🗳️ Ruler Council voted — <b>{fallen.name}</b> "
                f"was cast down to the Basement!"
            )

    # ── Phase 4: Balance ruler count ─────────────────────────────────────────
    gs.balance_rulers(log)

    # ── Phase 5: Elimination vote (selected rounds only) ─────────────────────
    elim = {}
    if gs.round in ELIMINATION_ROUNDS:
        elim = run_elimination_vote(gs.contestants, gs.alliances)
        if elim.get("eliminated"):
            victim          = elim["eliminated"]
            victim.eliminated = True
            gs.eliminated_at[victim.name] = gs.round
            log.append(
                f"💀 <b>{victim.name}</b> received the most votes "
                f"and was ELIMINATED from the show!"
            )
            # Balance again in case we lost a ruler
            gs.balance_rulers(log)

    # ── Phase 6: Refresh influences ─────────────────────────────────────────
    gs.refresh_influences()

    # ── Phase 7: Check finale ────────────────────────────────────────────────
    if gs.round >= TOTAL_ROUNDS:
        survivors = gs.rulers
        if survivors:
            gs.winner = max(survivors, key=lambda c: c.influence)
        gs.game_over = True
        winner_name  = gs.winner.name if gs.winner else "No one"
        log.append(f"🏆 THE SHOW IS OVER! Winner: <b>{winner_name}</b>")

    # ── Compile round log ────────────────────────────────────────────────────
    round_log = {
        "round":      gs.round,
        "events":     log,
        "task":       task,
        "rise":       rise_result,
        "council":    council,
        "elimination": elim,
        "prize_pool": gs.prize_pool,
        # Snapshot for charts
        "rulers":     [c.name for c in gs.rulers],
        "workers":    [c.name for c in gs.workers],
    }
    gs.round_logs.append(round_log)
    return round_log