"""Exercise 4: speed and time for each km."""

distance_km = 10
total_seconds = 52 * 60 + 30
speed = distance_km / (total_seconds / 3600)
seconds_per_km = total_seconds // distance_km
print(f"Speed: {speed:.2f} km per hour")
print(f"Each km: {seconds_per_km // 60} min {seconds_per_km % 60} s")
