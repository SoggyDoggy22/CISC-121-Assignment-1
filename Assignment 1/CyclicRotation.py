# defines a function that takes a list A and an integer K, and rotates the list A to the right by K positions.
def solutions(A, K):

    # check if the list is empty, if so return it as is
    if len(A) == 0:
        return A

    # print the original list before any rotations
    print("original list:", A)

    # perform K rotations on the list A
    for i in range(K):

        # store the last element of the list A
        last = A[-1]

        # shift all elements of the list A to the right by one position
        for j in range(len(A) - 1, 0, -1):
            A[j] = A[j - 1]

        # place the last element at the first position of the list A
        A[0] = last

        # print the list after each rotation
        print("list after rotation", i + 1, ":", A)

    # return the rotated list A
    return A 

solutions([3, 8, 9, 7, 6], 3)