# defines function that will find missing number in a list
def solution(A):

    # sorts given array
    sorted_array = sorted(A)

    # loops through the length of the list with i as the counter
    for i in range(1, len(A) + 1):

        # if the counter is not the same as the item checked, return i as the missing number
        if i != sorted_array[i - 1]:
            return i

    # since the missing number was not found with incrementation, the missing number must be at the end of the list
    return len(A) + 1


print("The missing element is:", solution([1,2,6,7,5,4,8,9,3,12,11]))