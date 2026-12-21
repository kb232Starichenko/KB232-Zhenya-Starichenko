def find_insert_position(sorted_list, value):
    """Повертає індекс, куди треба вставити value, щоб список залишився відсортованим."""
    for i, item in enumerate(sorted_list):
        if value <= item:
            return i
    return len(sorted_list)

def main():
    sorted_list = [1, 3, 5, 7, 9]
    print("=== Пошук позиції для вставки ===")
    print("Відсортований список:", sorted_list)

    raw = input("Введіть нове значення: ").strip()
    try:
        value = int(raw)
    except ValueError:
        value = raw  # якщо ввели не число — працюємо як з рядком

    pos = find_insert_position(sorted_list, value)
    print(f"Значення {value!r} потрібно вставити на позицію {pos}")

    sorted_list.insert(pos, value)
    print("Список після вставки:", sorted_list)

if __name__ == "__main__":
    main()