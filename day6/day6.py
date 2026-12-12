input_file = "input"

def parse_line(line: str):
  dash_idx = line.index('-')
  main = line[:dash_idx]
  nodes = line[dash_idx+1:].split(',')

  return main, nodes

def update_neighbors(node: str, neighbors, link_counts: dict):
  ns = link_counts.get(node, set())
  ns.update(neighbors)
  link_counts[node] = ns

def walk_nodes_cross_corner(start:str, stop_at_idx: int):
  current = start
  for i in range(stop_at_idx):
    neighbors = node_neighbors[current]
    neighbors_list = list(neighbors)
    shared_nodes = []
    for j in range(len(neighbors_list)-1):
      ngb_j1 = node_neighbors[neighbors_list[j]]
      ngb_j2 = node_neighbors[neighbors_list[j+1]]
      shared_nodes = ngb_j1.intersection(ngb_j2)
    shared_nodes.discard(current)
    next = shared_nodes.pop()
    # clean up 
    next_neighbors = node_neighbors[next].difference(neighbors)
    node_neighbors[next] = next_neighbors
    node_neighbors.pop(current)
    for ngb in neighbors:
      node_neighbors.pop(ngb)
    # setup for next loop
    current = next

  return current

node_neighbors = dict()

with open(input_file) as file:
  for line in file:
    if line == '\n':
      continue

    line = line.strip()
    main, nodes = parse_line(line)
    update_neighbors(main, nodes, node_neighbors)

    for n in nodes:
      update_neighbors(n, [main], node_neighbors)

# get the 4 corners
sort_val_asc = sorted(node_neighbors.items(), key=lambda each: len(each[1]))
print(sort_val_asc)
corner_nodes = []
edges_nodes = []
for k,v in sort_val_asc:
  if len(v) == 2:
    corner_nodes.append(k)
  elif len(v) == 3:
    edges_nodes.append(k)
  else:
      break

# find middle point: 
single_edge_size = len(edges_nodes) // 4
middle_point_idx = single_edge_size // 2 + 1
print(single_edge_size)
print(middle_point_idx)

## new approach: take 1 corner, walk diagnoally until mid-point
first_node = corner_nodes[0]
current = walk_nodes_cross_corner(first_node,middle_point_idx)

print(current)





