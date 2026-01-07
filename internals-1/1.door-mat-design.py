def door_mat_design(N, M):

    for i in range(1, N, 2):
        pattern = (".|." * i).center(M, "-")
        print(pattern)

    welcome = "WELCOME".center(M, "-")
    print(welcome)

    for i in range(N-2, -1, -2):
        pattern = (".|." * i).center(M, "-")
        print(pattern)

N, M = map(int, input().split())

door_mat_design(N, M)  # M = 3*N