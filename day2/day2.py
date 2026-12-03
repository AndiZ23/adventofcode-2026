WAYPOINTS = ['r','o', 'y', 'g', 'b', 'v']

# refresh next waypoints
def refresh_waypoints(waypoints: list, atIdx: int):
  after = waypoints[atIdx+1:]
  # print(after)
  before = waypoints[:atIdx+1]
  # print(before)
  return after+before

def resetPath():
  return refresh_waypoints(WAYPOINTS, 0)

# part 1
def distance(input: list):
  path = resetPath()
  distance = 0
  for c in input:
    # print(f'Next {c}')
    idx = path.index(c)
    # print(f'{idx+1} steps')
    path = refresh_waypoints(path, idx)
    # print(f'path ahead: {path}')
    distance = distance + idx + 1
  print(f'Total {distance}')

# part 1 examples
distance(list('roygbv'))
distance(list('vbgyor'))
distance(list('vvvvvv'))

# part 1 full input
with open("input", encoding="utf-8") as file:
  fullInput = file.read()
  distance(list(fullInput.strip()))

## part 2
original_input = list(fullInput.strip())

def rearrange(input: list):
  new_input = ''
  path = resetPath()
  path.reverse()
  for p in path:
    count = input.count(p)
    new_input = new_input + p*count

  return new_input

# part 2 examples
def test(input: list):
  re_input = rearrange(input)
  # print(re_input)
  distance(list(re_input))

test(list('rybryb'))
test(list('vrvbvg'))
test(list('groovyyoyo'))
test(list('roygbvroygbvroygbv'))

test(original_input)