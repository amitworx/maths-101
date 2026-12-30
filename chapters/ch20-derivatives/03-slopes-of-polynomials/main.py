"""Speed at one moment, as a limit."""


def fallen(t):
    """Return how far a stone has fallen after t seconds, in metres."""
    return 5 * t**2


for h in (1, 0.1, 0.01, 0.001):
    speed = (fallen(2 + h) - fallen(2)) / h
    print(f"from 2 to {2 + h} s: {speed:.4f} m/s")
