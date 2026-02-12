"""
Python functional programming classwork
Ryan Mattfeld AND Elizabeth von Briesen

"""
import functools
from functools import reduce

#Create and test a solution to solve the following problems using
# functional programming:
strs = ["elon", "mascot", "phoenix", "clemson", "has", "tiger", "niner", "eagle"]
ints = [13, 17, 7, 2, 4, 15, 32, 90]

# Problem 1: Given a list of Strings, create and print a list of strings, but
# omit any that contain an 'o'. EX) given the inputs in "strs" above, the result
# should be a list with ["elon", "phoenix", "clemson", "tiger", "niner"] - Print your result to test
filteredList = list(filter(lambda x : "o" not in x, strs))
print("Problem 1: ", filteredList)

# Problem 2: Given a list of Strings, first append an 'i' to the end,
# then remove any strings that contain the substring 'ni'.
answer2 = list(filter(
    lambda x : "ni" not in x,
    map(lambda x : x + "i", strs)
))
print("Problem 2: ", answer2)


# PROBLEM 3: Given a collection of Integers, create and print a list with all numbers
# between 12 and 19 omitted
answer3 = list(filter(
    lambda x : x > 12 and x < 19, ints
))
print("Problem 3: ", answer3)

# Problem 4: Given a list of integers, remove any with two or more digits.
# Then, sum the squares of all remaining numbers and add the product to 42.
answer4 = 42 + sum(map(
    lambda x : x**2,
    filter(lambda x : not x >= 10, ints)
))
print("Problem 4: ", answer4)

# Problem 5: Given a list of Strings, create and print a list of strings by first
# removing any with lengths between 4 and 6 (inclusive), then add a "z" after the
# first letter of each remaining word.
answer5 = list(
    filter(lambda x : not (len(x) >= 4 and len(x) <= 6),
    map( lambda x : x + "z", strs))
)
print("Problem 5: ", answer5)


# Problem 6: Given a list of integers, create and print a list of each of the
# numbers multiplied by 7, removing any of the resulting values that end in 1.
answer6 = list(
    map(lambda x : x * 7,
    filter(lambda x : x % 10 != 1, ints))
)
print("Problem 6: ", answer6)

# Problem 7: Given a collection of integers, remove any that end in 7, then
# add together each of the remaining numbers plus an additional 2 every time
# a pair of numbers is added.
#
# EX: If we had a list with the following remaining
# values (after numbers ending in 7 are removed): [5,2,4,15,90].
#The math requested for this problem would result in:
# (5 + 2 + 2) # given that the first two values are 5 and 2, add them plus 2
# (9 + 4 + 2) # Given 11 from the prior sum, add 4 plus 2 extra
# (15 + 15 + 2)// Given 17 from the prior sum, add 15 plus 2 extra
# (32 + 90 + 2)// Finally, add 90 plus 2 to the running sum to get the result of 124
# HINT: This is a relatively easy operation - the whole process can be accomplished with
# two function calls.
answer7 = reduce(
    lambda x, y : x + y +2,
    filter(lambda x : x % 10 != 7, ints)
)
print("Problem 7: ", answer7)