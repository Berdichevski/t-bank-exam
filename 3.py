def solve(m, a):
    a1 = a[0]
    a2 = a[1]

    changes_needed = []

    for ai in a:
        if a1 <= ai <= a2:
            changes_needed.append(0)
        else:
            if ai < a1:
                changes_needed.append(a1 - ai)
            elif ai > a2:
                changes_needed.append(ai - a2)

    changes_needed.sort()
    changes_needed = changes_needed[2:]

    result = sum(changes_needed[:m])

    return result


n, m = map(int, input().split())
a = list(map(int, input().split()))
print(solve(m, a))
