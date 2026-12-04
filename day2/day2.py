# Day 2

# First thoughts for solving this problem
# what if we number each of the positions 
# r = 0 ; o = 1 ; y = 2 ; g = 3 ; b = 4 ; v = 5

# if the robot moves from r to o that would be o - r = 1 
# if the robot moves from o to b that would be b - o = 3 
# if the robot moves from b to r that would be r - b = -4 -- INCORRECT

# we need it to be cyclic so what if we add 5 and mod 5 

# if the robot moves to o from r that would be (5 + 1) mod 5 = 1
# if the robot moves from o to b that would be (5 + 3) mod 5 = 3
# if the robot moves from b to r that would be (5 + (-4)) mod 5 = 2
# if the robot moves from b to b that would be (5 + 4 - 4) mod 5 = 0  

# in general its 5 + instr - curr mod 5


# First lets read the file

input_file = open("input.txt", "r")

program = input_file.read()

test_program = "obbvb"

inputs = {
    "r" : 6,
    "o" : 1,
    "y" : 2,
    "g" : 3,
    "b" : 4,
    "v" : 5
}

curr = 0 
acc = 0
for char in program.strip("\n"):
    instr = inputs.get(char)
    new = (6 + instr - curr) % 6
    if new == 0: new += 6
    acc += new
    curr += new
    curr = curr % 6

print(acc)


# Part 2
#
# We are looking to find the longest program now
# Im thinking we can just convert the list, sort it in descending order then run the same program

prog_lst = []
for char in program.strip("\n"):
    prog_lst.append(inputs.get(char))
    prog_lst.sort(reverse = True)

curr = 0
acc = 0

# modified from above
for move in prog_lst:
    new = (6 + move - curr) % 6
    if new == 0: new += 6
    acc += new
    curr += new
    curr = curr % 6

print(acc)