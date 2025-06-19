def is_collinear(p1, p2, p3):
    # Проверка на коллинеарность
    return (p1[0] * (p2[1] - p3[1]) + p2[0] * (p3[1] - p1[1]) + p3[0] * (p1[1] - p2[1])) == 0


def count_non_degenerate_triangles(points):
    count = 0

    seen = []
    for a in points:
        for b in points:
            for c in points:
                if (a not in seen) and (b not in seen) and (c not in seen):
                    if not is_collinear(a, b, c):
                        count += 1
                        seen.append(a)
                        seen.append(b)
                        seen.append(c)

    return count



n = int(input())
points = []

for i in range (n):
    points.append(list(map(int, input().split())))

print(count_non_degenerate_triangles(points))