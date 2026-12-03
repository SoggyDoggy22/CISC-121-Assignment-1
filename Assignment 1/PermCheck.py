# this function will check if a list is a permutation
def solution(A):

    # sorts given array
    sorted_array = sorted(A)

    # loops through the length of the list with i as the counter
    for i in range(1, len(A) + 1):

        # if the counter is not the same as the item checked, then either there is a missing number or dupe, the list is not a permutation
        if i != sorted_array[i - 1]:
            return 0

    # the list is a permutation
    return 1


print("Is this a permutation?", solution([1,2,6,7,5,4,8,9,3,12,11]))