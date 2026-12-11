"""
vectorized_ops.py ΓÇö High-Performance NumPy Mathematical Kernels
Data Science Club (DSC KLE) ΓÇö Sprint Challenge Week 2
"""

import hashlib
import numpy as np

# ==============================================================================
# RECRUIT IDENTIFIER
# ==============================================================================

STUDENT_USN = "01FE25BCI025"


def get_student_seed(usn: str) -> int:
    """Generates a deterministic integer seed from a student USN."""
    h = hashlib.md5(usn.strip().upper().encode("utf-8")).hexdigest()
    return int(h[:8], 16) % 100000


# ==============================================================================
# TASK 1: EUCLIDEAN DISTANCE
# ==============================================================================

def euclidean_distance_loop(a: np.ndarray, b: np.ndarray) -> float:
    """Computes Euclidean distance using pure Python loops."""
    assert len(a) == len(b), "Arrays must be of identical length"

    total = 0.0

    for i in range(len(a)):
        diff = a[i] - b[i]
        total += diff * diff

    return float(total ** 0.5)


def euclidean_distance_vectorized(a: np.ndarray, b: np.ndarray) -> float:
    """Computes Euclidean distance using vectorized NumPy operations."""
    diff = a - b
    squared = diff * diff
    return float(np.sqrt(np.sum(squared)))


# ==============================================================================
# TASK 2: PAIRWISE DISTANCE MATRIX
# ==============================================================================

def pairwise_distance_matrix(X: np.ndarray) -> np.ndarray:
    """
    Computes all pairwise Euclidean distances using broadcasting.
    No Python loops are used.
    """

    diff = X[:, np.newaxis, :] - X[np.newaxis, :, :]

    distances = np.linalg.norm(diff, axis=2)

    return distances


# ==============================================================================
# TASK 3: ORDINARY LEAST SQUARES (OLS)
# ==============================================================================

def fit_ols(X: np.ndarray, y: np.ndarray) -> np.ndarray:
    """
    Computes Ordinary Least Squares weights using the pseudoinverse.

    Formula:
    theta = (X.T @ X)^-1 @ X.T @ y
    """

    theta = np.linalg.pinv(X.T @ X) @ X.T @ y

    return np.asarray(theta).reshape(-1)
