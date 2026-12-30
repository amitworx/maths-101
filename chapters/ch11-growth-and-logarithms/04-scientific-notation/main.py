"""Scientific notation in Python."""

sun_metres = 1.496e11
virus_metres = 1e-7

print(sun_metres)
print(virus_metres)
print(f"{149_600_000_000:.3e}")
print(f"{sun_metres / virus_metres:.1e} viruses in a row would reach the Sun")
