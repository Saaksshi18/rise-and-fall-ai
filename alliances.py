import numpy as np


class AllianceNetwork:
    """Pairwise alliance strength matrix, values in [0, 1]."""

    def __init__(self, n: int):
        rng = np.random.default_rng(seed=42)
        self.matrix = rng.uniform(0.25, 0.55, (n, n))
        np.fill_diagonal(self.matrix, 0.0)

    def cooperate(self, i: int, j: int, boost: float = 0.07):
        self.matrix[i][j] = min(1.0, self.matrix[i][j] + boost)
        self.matrix[j][i] = min(1.0, self.matrix[j][i] + boost)

    def betray(self, i: int, j: int, penalty: float = 0.12):
        self.matrix[i][j] = max(0.0, self.matrix[i][j] - penalty)
        self.matrix[j][i] = max(0.0, self.matrix[j][i] - penalty)

    def strength(self, i: int) -> float:
        row    = self.matrix[i]
        active = row[row > 0]
        return float(active.mean()) if len(active) else 0.0