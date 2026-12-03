
from operator import itemgetter

existing_nums = dict()

with open("input", encoding="utf-8") as file:
  for line in file:
    num = line.strip()
    if num not in existing_nums:
      existing_nums[num] = 1

    else:
      time_appeared = existing_nums.get(num)
      existing_nums[num] = time_appeared + 1
      
topdown_nums = sorted(existing_nums.items(), key=itemgetter(1), reverse=True)
top3 = topdown_nums[0:3]

top3 = list(map(itemgetter(0), top3))
top3 = list(map(int, top3))

result_top = 1
for i in top3:
  result_top = i * result_top

bottom3 = topdown_nums[-3:]
bottom3 = list(map(itemgetter(0), bottom3))
bottom3 = list(map(int, bottom3))

result_bottom = 1
for i in bottom3:
  result_bottom = i * result_bottom
print(bottom3)
  
print(result_top)
print(result_bottom)