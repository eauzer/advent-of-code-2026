input_file = open("input.txt", "r")

input_nums = {}

while (True):
    line = input_file.readline()
    if line == "": 
        break
    if line.strip("\n") in input_nums:
        count = input_nums[line.strip("\n")] =  input_nums[line.strip("\n")] + 1
    else: 
      input_nums.update({line.strip("\n"): 0})


# Find the 3 maxes
max1 = min(input_nums, key=input_nums.get)
input_nums.pop(max1)
print(max1)

max2 = min(input_nums, key=input_nums.get)
input_nums.pop(max2)
print(max2)

max3 = min(input_nums, key=input_nums.get)
input_nums.pop(max3)
print(max3)

print(int(max1) * int(max2) * int(max3))
input_file.close()
