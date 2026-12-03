# Day 2

# First thoughts for solving this problem
# what if we number each of the positions 
# r = 0 ; o = 1 ; y = 2 ; g = 3 ; b = 4 ; v = 5

# if the robot moves to o from r that would be o - r = 1 
# if the robot moves from o to b that would be b - o = 3 
# if the robot moves from b to r that would be r - b = -4 -- INCORRECT

# we need it to be cyclic so what if we add 5 and mod 5 

# if the robot moves to o from r that would be mod( 5 + o - r ) = mod(5 + 1) = 1
# if the robot moves from o to b that would be mod( 5 + b - o ) = mod(5 + 3) = 3
# if the robot moves from b to r that would be mod( 5 + r - b ) = mod(5 + (-4)) = 1