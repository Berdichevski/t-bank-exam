def min_parts_to_split(n, s, lengths):
    # Инициализация переменной для подсчета частей
    current_part_length = 0
    num_parts = 1  # Мы уже начинаем с одной части

    for length in lengths:
        # Если текущий сегмент можно добавить в текущую часть
        if current_part_length + length <= s:
            current_part_length += length
        else:
            # Иначе начинаем новую часть
            num_parts += 1
            current_part_length = length

    return num_parts


# Ввод данных
n, s = map(int, input().split())
lengths = list(map(int, input().split()))

# Получение ответа
result = min_parts_to_split(n, s, lengths)

# Вывод результата
print(result)
