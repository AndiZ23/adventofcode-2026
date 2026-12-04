import os
tree = '#'

def read_input(filename: str):
  parsed = []
  with open(filename, encoding='utf-8') as file:
    for line in file:
      if line != '\n':
        parsed.append(list(line.strip()))

    return parsed


def count_square(forest: list):
  max_size = len(forest[0])
  count = 0
  tree_points = []
  for i in range(max_size):
    for j in range(max_size):
      if forest[i][j] == tree:
        tree_points.append((i,j))

    if max_size < 6:
      print(forest[i])

  # print(tree_points)
  for step in range(1, max_size):
    for i,j in tree_points:
      if i+step > max_size -1 or j+step > max_size -1:
        continue
      points_set = {(i,j)}
      points_set.add((i, j+step))
      points_set.add((i+step,j))
      points_set.add((i+step, j+step))
      if len(points_set) == 4 and points_set.issubset(tree_points):
        # print(i, j)
        # print((i, j+step))
        # print((i+step,j))
        # print((i+step, j+step))
        # print(points_set)
        count += 1

  return count


for f in os.scandir('.'):
  if f.is_file and f.name.startswith('input-f'):
    forest = read_input(f.name)
    print(f'{f.name}: {count_square(forest)}')