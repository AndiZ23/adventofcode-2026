from .day7 import solve_trail, find_solving_trail, SolvingTrail
# Part 2: find X
X = 'X'
# for undefined points (for a point SOME not having a 'SOME is blahblah' line, but is referenced by other points)
# find reversed referencing points
def find_solving_trail_reverse(target_point: str):
  pass

# recursion
def recursive_solve_trail_segment(trail_segment: SolvingTrail):
  if trail_segment.complete:
    solve_trail(trail_segment.trail)
    return trail_segment

  blocker = trail_segment.trail[0]
  blocker_trail = find_solving_trail(blocker)
  return recursive_solve_trail_segment(blocker_trail)

while True:
  X_trail = find_solving_trail(X)
  if X_trail.complete:
    solve_trail(X_trail)
    break
  
  blocker = X_trail.trail[0]
  blocker_trail = find_solving_trail(blocker)
  if blocker_trail.complete:
    solve_trail(blocker_trail)
  else:
    pass