import re
from itertools import product

input_example = "[9] [*9] [/2] [1->9] [oct] [bksp]" # answer: 4268
input = "[oct] [0->7] [1->9] [bksp] [*9] [/2] [4] [9] [*8]"

# starting buttons that give a non-zero : [0->non_zero] or [non_zero]
VALID_FIRST_REGEX = re.compile(r'\[([1-9]+)\]|\[0->([1-9])\]')
A_REGEX = re.compile(r'\[([0-9]+)\]')   # [A]
REPLACE_REGEX = re.compile(r'\[(\d)->(\d)\]') # [A->B]
MULTIPLY_REGEX = re.compile(r'\[\*(\d)\]')
DIVIDE_REGEX = re.compile(r'\[\/(\d)\]')

def parse_buttons(input):
  buttons = []
  btn1_options = []

  for m in re.finditer(r'\[\S+\]', input):
    btn = m.group()
    buttons.append(btn)
    if VALID_FIRST_REGEX.match(btn):
      btn1_options.append(btn)
  return buttons, btn1_options

def under_4_digits(num: int):
  return len(str(num))<=4

# calculate one series of button presses
def calculate(operations: list, valid_1st_btns: list):
  # operaions: an iterable consist of any number of btn presses, order starts from 0
  result = 0
  for btn in operations:
    if result == 0: # usually 1st btn
      if btn not in valid_1st_btns:
        return 0

      result += int(VALID_FIRST_REGEX.match(btn).group()[-2:-1])
      continue
    
    # following btn presses
    if m := A_REGEX.match(btn):
      new_res = int(str(result) + str(m.group(1)))
      if under_4_digits(new_res):
        result = new_res
    elif m := REPLACE_REGEX.match(btn):
      old, new = m.group(1, 2)
      result = int(str(result).replace(old, new))
    elif m := MULTIPLY_REGEX.match(btn):
      new_res = result * int(m.group(1))
      if under_4_digits(new_res):
        result = new_res
    elif m := DIVIDE_REGEX.match(btn):
      result //= int(m.group(1))
    elif 'oct' in btn:
      new_res = int(format(result, 'o'))
      if under_4_digits(new_res):
        result = new_res
    elif 'bksp' in btn:
      bk = str(result)[:-1]
      if bk == '':
        result = 0
      else:
        result = int(str(result)[:-1])

  return result

# find all distinct numbers calculated by up to 3 buttons push, a button can be pressed repeatly
def get_all_combos(all_btns:list, valid_1st_btns: list):
  combos = []
  # singles
  combos.append(list(valid_1st_btns)) # singles
  # doubles
  doubles = []
  for b1 in valid_1st_btns:
    for b2 in all_btns:
      doubles.append((b1, b2))
  combos.append(doubles)

  # triples
  triples = []
  last2_btns = list(product(all_btns, repeat=2))
  for b1 in valid_1st_btns:
    for tuple_b2_3 in last2_btns:
      b2, b3 = tuple_b2_3
      triples.append((b1, b2, b3))
  combos.append(triples)
  
  return combos

# main 
all_btns, valid_b1s = parse_buttons(input)
combos = get_all_combos(all_btns, valid_b1s)
result_set = set()
for combo in combos: # combos: group by # of presses
  for ops in combo: # op: each series of button presses (up to 3 btns)
    result = calculate(ops, valid_b1s)
    if result > 0:
      print(ops, result)
      result_set.add(result)

total = sum(result_set)
print(total)

## temp playground
# list1=[9,8]
# list2 = product(range(2), repeat=2)
# print(list(product(list1, list2, repeat=1)))

# last2_btns = list(product(all_btns, repeat=2))
# print(last2_btns)

# m = VALID_FIRST_REGEX.match('[0->7]')
# print(m.group()[-2:-1])