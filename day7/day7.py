SHOVEL = 'SHOVEL'
loc_dict = dict() # location ID : { instruction str, coordinate tuple }

def str_to_int_tuple(coor_str: tuple):
  strX, strY = coor_str
  return tuple([int(strX), int(strY)])

def solve_between(between_points: list):
  # canSolve = False
  # sumXs =0, sumYs =0
  for i in range(0, len(between_points), 2):
    btw1 = between_points[i]
    btw2 = between_points[i+1]
    btw1_detail = loc_dict.get(btw1, LocationDetail())
    btw2_detail = loc_dict.get(btw2, LocationDetail())
    if btw1_detail.isKnown() and btw2_detail.isKnown():
      solve_coor = tuple((n1 + n2)//2 for n1, n2 in zip(btw1_detail.coordinate, btw2_detail.coordinate))
      return solve_coor

  #   rp_detail = loc_dict[rp]
  #   if rp_detail.isKnown():
  #     rp_x, rp_y = rp_detail.coordinate
  #     sum_Xs += rp_x
  #     sum_Ys += rp_y
  #   else:
  #     canSolve = False
  #     break
  # if canSolve:
  #   return tuple([int(sum_Xs/2), int(sum_Ys/2)])

  return None

def solve_from(from_point: str, offsets_str: str):
  fp_detail = loc_dict.get(from_point, LocationDetail())
  if fp_detail.isKnown():
    fp_x, fp_y = fp_detail.coordinate
    offsets = offsets_str.split(',')
    solve_x = fp_x + int(offsets[0])
    solve_y = fp_y + int(offsets[1])
    return tuple([solve_x, solve_y])

  return None

class LocationDetail:
  def __init__(self, coordinate: tuple = None, instr: list = []):
    self.coordinate = None
    self.instr = []
    self.ref_points = []
    self.between_points = []
    self.from_points = dict()
    if coordinate:
      self.coordinate = str_to_int_tuple(coordinate)
    elif len(instr) > 0:
      self.instr = instr
      self.ref_points = self.parse_reference_points()

  def __str__(self):
    if self.coordinate:
      return f"{self.coordinate}"
    return f"Inst: {self.instr}; Refs: {self.ref_points}; Between: {self.between_points}; From: {self.from_points}"

  # initial parse only 
  def parse_reference_points(self):
    ref_points = []
    between_points = [] # list of points ['A', 'B']
    from_points = dict() # dict {point_id: 'N,M'} 
    if 'between' in self.instr:
      # 'between' 'A' 'and' 'B'
      between_points.append(self.instr[1])
      between_points.append(self.instr[3])
      ref_points.append(self.instr[1])
      ref_points.append(self.instr[3])
      self.try_self_solve('between')
    else:
      # 'N,M' 'from' 'A'
      from_points[self.instr[-1]] = self.instr[0]
      ref_points.append(self.instr[-1])
      self.try_self_solve('from')
    self.between_points = between_points
    self.from_points = from_points
    return ref_points

  # try to solve self's coordinate from existing refs
  def try_self_solve(self, type: str = ''):
    # skip if coordinate already known
    if self.isKnown():
      return 
    
    if type == 'between' or (type == '' and len(self.between_points) > 0):
      if c:= solve_between(self.between_points):
        self.coordinate = c
        return
    
    if type == 'from' or (type == '' and len(self.from_points) > 0):
      for fp, offsets_str in self.from_points.items():
        if c:= solve_from(fp, offsets_str):
          self.coordinate = c
          return 

  def fill_coordinate(self, coordinate: tuple):
    self.coordinate = coordinate

  def fill_instr(self, instr: list):
    if self.isKnown():
      return
    
    if len(self.instr) == 0:
      self.instr = instr
      self.parse_reference_points()
      return 

    self.instr.append(instr)

    if 'between' in instr:
      self.between_points.append(instr[1])
      self.between_points.append(instr[3])
      self.ref_points.append(instr[1])
      self.ref_points.append(instr[3])
      self.try_self_solve(type='between')
    else:
      self.from_points[instr[-1]] = instr[0]
      self.ref_points.append(instr[-1])
      self.try_self_solve(type='from')


  def isKnown(self):
    return self.coordinate is not None

# parse input
# Failure note: the full input may have multiple instructions for one key, so need to handle that
with open('input') as file:
  lines = file.readlines()
  for l in lines:
    split_str = l.strip().split()
    loc_id = split_str[0]
    loc_detail = loc_dict.get(loc_id)
    
    if split_str[2] == 'at':
      # known coordinate
      loc_coord = tuple(split_str[3].split(','))
      if loc_detail is None:
        loc_dict[loc_id] = LocationDetail(coordinate=loc_coord)
      else:
        loc_detail.fill_coordinate(loc_coord)
        loc_dict[loc_id] = loc_detail
    else:
      instr = split_str[2:]
      if loc_detail is None:
        loc_dict[loc_id] = LocationDetail(instr=split_str[2:])
      else:
        loc_detail.fill_instr(instr)
        loc_dict[loc_id] = loc_detail
        
    # print(f'{loc_id}: {loc_dict[loc_id]}')

class SolvingTrail:
  def __init__(self, complete: bool = False, trail: list = [], parent: list = []):
    self.complete = complete
    self.trail = trail
    self.parent = parent

# make a stack of referencing points until hitting the final known point(s)
def find_solving_trail(target_point: str) -> SolvingTrail:
  target_detail = loc_dict[target_point]
  ref_stacks = [target_point]
  ref_points = target_detail.ref_points
  while True:
    known_points = 0
    next_refs = []
    for rp in ref_points:
      ref_stacks.append(rp)
      rp_detail = loc_dict.get(rp)
      if rp_detail is None:
        # found an undefined point
        # recurrsive: need to solve this point first
        sub_trail = SolvingTrail(complete=False, trail=[rp], parent=ref_stacks)
        return sub_trail
      if rp_detail.isKnown():
        known_points += 1
      else:
        next_refs += rp_detail.ref_points

    if known_points == len(ref_points):
      break
    else:
      ref_points = next_refs

  print(ref_stacks)
  return SolvingTrail(complete=True, trail=ref_stacks)

# resolving each reference point from the trail, beginning from the tail
def solve_trail(trail: list):
  while True:
    if len(trail) == 1:
      break
    # from the last item: guarenteed known
    last = trail.pop()
    last_coor = loc_dict[last].coordinate
    second_last = trail[-1]
    second_last_detail = loc_dict[second_last]
    if second_last_detail.isKnown():
      # skip to the next one
      continue
    
    if len(second_last_detail.ref_points) == 1:
      # solve from the known point
      from_point = second_last_detail.ref_points[0]
      offsets_str = second_last_detail.instr[0]
      second_last_coor = solve_from(from_point, offsets_str)
      second_last_detail.fill_coordinate(second_last_coor)
      loc_dict[second_last] = second_last_detail
    else:
      # between 2 known points
      second_last_coor = solve_between(second_last_detail.ref_points) # potential holes: what if a point has 2 froms
      second_last_detail.fill_coordinate(second_last_coor)
      loc_dict[second_last] = second_last_detail

# Part 1: find SHOVEL
shovel_trail = find_solving_trail(SHOVEL)
if solve_trail.complete:
  solve_trail(shovel_trail.trail)

print(f'SHOVEL: {loc_dict[SHOVEL]}')

# Part 2: find X
X = 'X'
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
    


print(f'X: {loc_dict['X']}')