import re

def get_cost(filename: str):
  cost = 0
  with open(filename, encoding='utf-8') as file:
    for line in file:
      barcode = line.strip()
      cost += get_barcode_cost(barcode)

  return cost

def get_barcode_cost(barcode: str):
  if barcode == '\n':
    return 0
  # how many distinct explicit letters?
  b_set = set(barcode)
  b_set.discard('?')
  num_letters = len(b_set)

  # easy: 0 or 1 letter => costs 1
  if num_letters in [0, 1]:
    return 1

  cost = 0
  # 2+ distinct explicit letters
  for len_snippet in range(2, len(barcode)+1):
    if len_snippet == len(barcode):
      cost += len_snippet
      break

    snippet = barcode[:len_snippet]

    # verify snippet works segment by segment
    correct = True  
    for i in range(0, len(barcode), len_snippet):
      unit = barcode[i:len_snippet+i]
      for idx, bc in enumerate(unit):
        if bc != '?' and snippet[idx] == '?':
          snippet = snippet[:idx] + bc + snippet[idx+1:]
        if bc == '?' or snippet[idx] == '?' or bc == snippet[idx]:
          # match, next char
          continue
        # else this char doesn't match, 
        correct = False
        break
      if not correct:
        break

    if correct:
      cost += len_snippet
      break

  return cost
        
cost = get_cost('input')
print(cost)

# one_cost = get_barcode_cost('??v?gg??')
# print(one_cost)
        
      
# failed case: 'roygbv' 6
# ????r?o?  3
# o???b?g   5
# ??oyo??v  6
# ??b?g     3
# ??v?gg??  4  

# part2
def squash_input(filename):
  with open(filename, encoding='utf-8') as file:
    fullInput = file.read().replace('\n','')

  return fullInput

part2 = get_barcode_cost(squash_input('input'))
print(part2)