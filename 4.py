def min_operations(n, a, x, y, z):

    operations = [[float('inf')] * 3 for _ in range(n)]

    for i in range(n):
        if a[i] % x != 0:
            operations[i][0] = x - (a[i] % x)
        else:
            operations[i][0] = 0

        if a[i] % y != 0:
            operations[i][1] = y - (a[i] % y)
        else:
            operations[i][1] = 0

        if a[i] % z != 0:
            operations[i][2] = z - (a[i] % z)
        else:
            operations[i][2] = 0

    total_operations = float('inf')

    for i in range(n):
        for j in range(n):
            for k in range(n):
                if (i == j == k) and (operations[i][0] == operations[j][1] == operations[k][2]):
                    total_operations = min(total_operations,
                                           operations[i][0])
                elif (i == j) and (operations[i][0] == operations[j][1]):
                    total_operations = min(total_operations,
                                           operations[i][0] + operations[k][2])
                elif (i == k) and (operations[i][0] == operations[k][2]):
                    total_operations = min(total_operations,
                                           operations[i][0] + operations[j][1])
                elif (j == k) and (operations[j][1] == operations[k][2]):
                    total_operations = min(total_operations,
                                           operations[i][0] + operations[j][1])
                else:
                    total_operations = min(total_operations,
                                           operations[i][0] + operations[j][1] + operations[k][2])

    return total_operations


n, x, y, z = map(int, input().split())
a = list(map(int, input().split()))

print(min_operations(n, a, x, y, z))