# imports nessecary libraries
import math

# defines the solution to find the number of jumps needed for the frog to reach its destination
def solution(x, y, d):

    # determines distance the frog need to travel
    destination = y - x

    # divides the distance with how far the frog travels each jump and rounds up
    amount_of_steps = math.ceil(destination / d)

    # returns the number of jumps
    return amount_of_steps

print("The frog has to jump", solution(2, 14, 11), "times to reach or past his destination.")