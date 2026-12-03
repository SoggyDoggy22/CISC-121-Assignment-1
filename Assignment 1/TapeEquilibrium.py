
# this function checks the smallest tape equilibrium difference
def solution(A):

    # sums up array A
    total_sum = sum(A)

    left_sum_total = 0

    # Initializes the smallest split as the leftmost element subtracted by the sum of every element rightmost of it
    smallest_num = abs(A[0] - (total_sum - A[0]))

    # checks every possible split, leaving at least one item on each side
    for i in range(0, len(A) - 1):

        # adds the the left side sum
        left_sum_total += A[i]

        # calculates the right side sum by subtracting the leftside from the total
        right_sum_total = total_sum - left_sum_total

        # calculates the absolute difference of the two sides
        difference = abs(left_sum_total - right_sum_total)

        # if the difference is smaller then the smallest number, replace smallest number with difference
        if difference < smallest_num:
            smallest_num = difference

    # returns the smallest number
    return smallest_num


# tests the function using an example list
print("The smallest tape equilibrium difference is:", solution([3,1,2,4,3,4,5,67,34,54,765,9,0,4,1,1,4,65,6,0]))