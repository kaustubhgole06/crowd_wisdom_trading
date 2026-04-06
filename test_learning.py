
from agents.learning_loop import log_outcome, get_best_niches

# Simulate some outcomes
log_outcome("Rockets vs Warriors", "NBA", followed=True, was_correct=True)
log_outcome("Lakers vs Mavericks", "NBA", followed=True, was_correct=True)
log_outcome("Hornets vs Timberwolves", "NBA", followed=True, was_correct=False)
log_outcome("US forces enter Iran", "Geopolitics", followed=True, was_correct=False)
log_outcome("Trump talk to Xi", "Geopolitics", followed=True, was_correct=True)

print("\n--- Best niches to follow ---")
rankings = get_best_niches()
for r in rankings:
    print(f"{r['niche']}: {r['accuracy']:.0f}% accuracy ({r['total_followed']} followed)")