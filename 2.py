def max_price(a):
    max_value = max(a)
    powers_of_two = []

    i = 0
    while (2 ** i) <= max_value:
        powers_of_two.append(2 ** i)
        i += 1

    for money in a:
        found = False

        for i in range(len(powers_of_two) - 1, -1, -1):  # начинаем с самой дорогой
            if powers_of_two[i] > money:
                continue
            for j in range(i - 1, -1, -1):
                if powers_of_two[i] + powers_of_two[j] > money:
                    continue
                for k in range(j - 1, -1, -1):
                    total = powers_of_two[i] + powers_of_two[j] + powers_of_two[k]
                    if total <= money:
                        print(total)
                        found = True
                        break
                if found:
                    break
            if found:
                break

        if not found:
            print(-1)

n = int(input())
a = []
for i in range (n):
    a.append(int(input()))

max_price(a)
