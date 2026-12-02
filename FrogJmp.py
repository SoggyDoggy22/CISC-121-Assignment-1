# defines the solution to find the number of jumps needed for the frog to reach its destination
def solution(x, y, d):

    # checks if the frog has already past its destination
    if x > y:
        print("The frog is already past the goal")
        return

    # initializes the amount of jump it needs
    num_of_jumps = 0

    # while the frog is not past its destination
    while x < y:

        # the frog jumps d distance and the amount of jumps increments
        x += d
        num_of_jumps +=1

    # returns the number of jumps
    return num_of_jumps

print("The frog has to jump", solution(1, 10, 1), "times to reach or past his destination.")