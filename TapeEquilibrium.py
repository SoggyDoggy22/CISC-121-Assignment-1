# calculates the sum of all numbers in a list
def sum(A):
    # starts the sum at 0
    sum = 0

    # loops through each item in the list
    for item in A:
        # adds the current item to the total
        sum += item

    # returns the total sum
    return sum


# finds the smallest number in a list
def find_smallest(A):
    # assumes the first item is the smallest
    smallest_num = A[0]

    # checks each item in the list
    for item in A:
        # updates the smallest number if a smaller one is found
        if item < smallest_num:
            smallest_num = item

    # returns the smallest number found
    return smallest_num


# this function checks the smallest tape equilibrium difference
def solution(A):

    # checks if the list is empty
    if len(A) == 0:
        return None

    # stores the differences between the left and right sides
    difference_result_list = []

    # checks every possible split, leaving at least one item on each side
    for i in range(1, len(A)):
        # calculates the absolute difference between the two sides
        difference = abs(sum(A[:i]) - sum(A[i:]))

        # adds the difference to the list
        difference_result_list.append(difference)

    # displays all the calculated differences
    print(difference_result_list)

    # returns the smallest difference
    return find_smallest(difference_result_list)


# tests the function using an example list
print("The smallest tape equilibrium difference is:", solution([3,1,2,4,3,4,5,67,34,54,765,9,0,4,1,1,4,65,6,0]))