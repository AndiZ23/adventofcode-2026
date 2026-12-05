import os
tree = '#'

def read_input(filename: str):
  parsed = []
  with open(filename, encoding='utf-8') as file:
    for line in file:
      if line != '\n':
        parsed.append(list(line.strip()))

    return parsed

# def count_squares2(forest: list):
#   max_size = len(forest[0])
#   count = 0
#   for i in range(max_size): # col
#     for j in range(max_size): # row
#       if forest[i][j] == tree:
#         point_a = (i, j)
#         for k in range(j+1, max_size): # same row, right part
#           if forest[i][k] == tree:
#             point_b = (i, k)
#             if verify_c_d(point_a, point_b, forest, max_size):
#               count += 1
        
#         for i2 in range(i+1, max_size): # move down
#           for j2 in range(max_size): # start from 0
#             if forest[i2][j2] == tree:
#               point_b = (i2, j2)
#               if verify_c_d(point_a, point_b, forest, max_size):
#                 count += 1
     
#   return count

# def verify_c_d(a, b, forest, max_size):
#   point_c, point_d = get_c_d(a, b)
#   if point_c[0] < max_size and point_c[1] < max_size and point_d[0] < max_size and point_d[1] < max_size:
#     if forest[point_c[0]][point_c[1]] == tree and forest[point_d[0]][point_d[1]] == tree:
#       return True
#   return False

def count_squares_from_tree(forest: list):
  max_size = len(forest[0])
  count = 0
  # get all trees
  tree_points = []
  for i in range(max_size):
    for j in range(max_size):
      if forest[i][j] == tree:
        tree_points.append((i, j))
  # print(tree_points)

  counted_squares = []
  for idx, a in enumerate(tree_points):
    for k in range(idx+1, len(tree_points)):
      b = tree_points[k]
      c, d = get_c_d(a, b)
      if c in tree_points and d in tree_points:
        if {a, b, c, d} not in counted_squares:
          count += 1
          counted_squares.append({a, b, c, d})

  return count

def points_delta(point_a: tuple, point_b: tuple): 
  x = point_a[0] - point_b[0]
  y = point_a[1] - point_b[1]
  return (x, y)

def get_c_d(a, b):
  delta = points_delta(a, b)
  point_c = (a[0]-delta[1], a[1]+delta[0])
  point_d = (b[0]-delta[1], b[1]+delta[0])
  return point_c, point_d

for f in os.scandir('.'):
  if f.is_file and f.name.startswith('input'):
    forest = read_input(f.name)
    print(f'{f.name}: {count_squares_from_tree(forest)}')

forest = read_input("../input-full")
print(f'{f.name}: {count_squares_from_tree(forest)}')