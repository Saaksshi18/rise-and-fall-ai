"""
Central game state.  Holds all contestants, alliances, prize pool,
and the history needed for charts.
"""
import random
import numpy as np
from contestants import Contestant
from alliances  import AllianceNetwork
from config     import NUM_CONTESTANTS, NUM_RULERS, NAMES


class GameState:

    def __init__(self):
        self.contestants: list[Contestant] = [
            Contestant(NAMES[i], i) for i in range(NUM_CONTESTANTS)
        ]
        self.alliances   = AllianceNetwork(NUM_CONTESTANTS)
        self.prize_pool  = 0
        self.round       = 0
        self.game_over   = False
        self.winner: Contestant | None = None

        # Logs
        self.eliminated_at: dict[str, int]    = {}   # name → round
        self.round_logs:    list[dict]         = []   # one entry per round
        self.prize_history: list[int]          = [0]  # prize_pool after each round

        # Assign initial roles randomly
        indices = list(range(NUM_CONTESTANTS))
        random.shuffle(indices)
        for rank, idx in enumerate(indices):
            self.contestants[idx].role = "Ruler" if rank < NUM_RULERS else "Worker"

    # ── Convenience views ────────────────────────────────────────────────────
    @property
    def rulers(self)  -> list[Contestant]:
        return [c for c in self.contestants if c.role == "Ruler"  and not c.eliminated]

    @property
    def workers(self) -> list[Contestant]:
        return [c for c in self.contestants if c.role == "Worker" and not c.eliminated]

    @property
    def active(self) -> list[Contestant]:
        return [c for c in self.contestants if not c.eliminated]

    # ── Influence refresh (called at end of every round) ─────────────────────
    def refresh_influences(self):
        for c in self.contestants:
            if c.eliminated:
                continue
            role_bonus   = 0.15 if c.is_ruler  else 0.0
            ally_bonus   = self.alliances.strength(c.idx) * 0.10
            resent_drag  = c.resentment * 0.12
            base = (
                0.30 * c.charisma
                + 0.25 * c.cunning
                + 0.20 * c.ambition
                + role_bonus
                + ally_bonus
                - resent_drag
                + np.random.uniform(-0.02, 0.02)
            )
            c.record_round(float(np.clip(base, 0.05, 0.99)))

    # ── Maintain ruler count ─────────────────────────────────────────────────
    def balance_rulers(self, log_lines: list[str]):
        """Ensure exactly NUM_RULERS rulers exist (promote best workers if short)."""
        while len(self.rulers) < NUM_RULERS and self.workers:
            promoted = max(self.workers, key=lambda w: w.influence)
            promoted.role = "Ruler"
            log_lines.append(f"📢 {promoted.name} was invited up to the Penthouse.")