def max_lower_degree_of_two(a):
    return 1 << (a.bit_length() - 1)

def second_max_lower_degree_of_two(a):
    return 1 << (a.bit_length() - 2)

# Пример использования:
n = int(input("Введите число: "))
print(f"Ближайшая степень 2: {max_lower_degree_of_two(n)}")

# Пример использования:
n = int(input("Введите число: "))
print(f"Ближайшая степень 2: {second_max_lower_degree_of_two(n)}")