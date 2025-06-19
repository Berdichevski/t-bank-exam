def f(n, k, a):

    result = []

    prev_arr = []
    for i in range (n):
        for j in range (n):
            if (i<j):
                prev_arr.append(a[i]+a[j])

    for p in range (k):
        arr = prev_arr.copy()
        for i in range(len(arr)):
            arr[i] = arr[i]**(p+1)
        result.append(sum(arr) % 998244353)

    for i in range (k):
        print(result[i])



n, k = map(int, input().split())
a = list(map(int, input().split()))

f(n, k, a)
