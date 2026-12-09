import re
from itertools import product

input_example = "[9] [*9] [/2] [1->9] [oct] [bksp]" # answer: 4268
input_small = "[9] [*9] [bksp]"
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

def over_4_digits(num: int):
  return len(str(num))>4

# calculate the result of a starting number with one btn press
def calculate(starting_num: int, btn: str): 
  result = 0 
  if m := A_REGEX.match(btn):
    result = int(str(starting_num) + str(m.group(1)))
  elif m := REPLACE_REGEX.match(btn):
    old, new = m.group(1, 2)
    result = int(str(starting_num).replace(old, new))
  elif m := MULTIPLY_REGEX.match(btn):
    result = starting_num * int(m.group(1))
  elif m := DIVIDE_REGEX.match(btn):
    result = starting_num // int(m.group(1))
  elif 'oct' in btn:
    result = int(format(starting_num, 'o'))
  elif 'bksp' in btn:
    bk = str(starting_num)[:-1]
    if bk == '':
      result = 0
    else:
      result = int(str(starting_num)[:-1])

  if over_4_digits(result):
    result = starting_num
  return result

def sum_all_results(all_btns:list, valid_1st_btns: list):
  results = set() 

  # singles
  for btn1 in valid_1st_btns:
    res = calculate(0, btn1)
    results.add(res)

  total = sum(results)
  last_round_set = {}

  # more than 1 presses
  while True:
    if len(last_round_set) == len(results):
      break

    last_round_set = results.copy()
    for num in last_round_set:
      for btn in all_btns:
        r = calculate(num, btn)
        if r not in results:
          results.add(r)
          total += r
          print(f'#{len(results)}: r; Total: {total}')

  return total

  # super inefficient way that crushed my wsl
  # num_of_presses_after_1st = 1
  # while True: # will manually break from the loop
  #   len_result_bf = len(results)
  #   print(f'{1+ num_of_presses_after_1st} presses: ')
  #   following_presses_combo = list(product(all_btns, repeat=num_of_presses_after_1st))
  #   for b1 in valid_1st_btns:
  #     for following_btns in following_presses_combo:
  #       ops = (b1,) + following_btns
  #       res = calculate(ops, valid_1st_btns)
  #       if res not in results:
  #         results.add(res)
  #         total += res
  #         print(f'Result #{len(results)}: {res}; Total: {total}')

  #   print(f"Num of distinct results\n  Before: {len_result_bf}  After: {len(results)}\n")
  #   if len_result_bf == len(results):
  #     # if results stop growing, break off while loop
  #     break
  #   else:
  #     num_of_presses_after_1st += 1
  
  # return total

# main 
all_btns, valid_b1s = parse_buttons(input)
total = sum_all_results(all_btns, valid_b1s)

print(total)

## temp playground
# list1=[9,8]
# list2 = product(range(2), repeat=2)
# print(list(product(list1, list2, repeat=1)))

# last2_btns = list(product(all_btns, repeat=2))
# print(last2_btns)

# print(list(product(all_btns, repeat=1)))