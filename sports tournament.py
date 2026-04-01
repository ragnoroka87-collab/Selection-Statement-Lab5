points = [12, 18, -5, 25, 30, 8]

# Replace negative with 0
points = [p if p >= 0 else 0 for p in points]

# Sort leaderboard
points.sort(reverse=True)

winner = points[0]
runner_up = points[1]

print("Leaderboard:", points)
print("Winner Points:", winner)
print("Runner-up Points:", runner_up)