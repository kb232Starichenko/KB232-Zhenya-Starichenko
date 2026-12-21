def test_extend():
    print("\n--- extend() ---")
    lst = [1, 2, 3]
    print("До:", lst)
    lst.extend([4, 5])
    print("Після extend([4, 5]):", lst)

def test_append():
    print("\n--- append() ---")
    lst = [1, 2, 3]
    print("До:", lst)
    lst.append(4)
    print("Після append(4):", lst)

def test_insert():
    print("\n--- insert(id, val) ---")
    lst = [1, 2, 3]
    print("До:", lst)
    lst.insert(1, 99)
    print("Після insert(1, 99):", lst)

def test_remove():
    print("\n--- remove(val) ---")
    lst = [1, 2, 3, 2]
    print("До:", lst)
    lst.remove(2)
    print("Після remove(2):", lst)

def test_sort():
    print("\n--- sort() ---")
    lst = [5, 2, 9, 1]
    print("До:", lst)
    lst.sort()
    print("Після sort():", lst)

def test_reverse():
    print("\n--- reverse() ---")
    lst = [1, 2, 3, 4]
    print("До:", lst)
    lst.reverse()
    print("Після reverse():", lst)

def test_copy():
    print("\n--- copy() ---")
    lst = [1, 2, 3]
    print("До:", lst)
    lst2 = lst.copy()
    lst2.append(4)
    print("Оригінал:", lst)
    print("Копія після append(4):", lst2)

def test_clear():
    print("\n--- clear() ---")
    lst = [1, 2, 3]
    print("До:", lst)
    lst.clear()
    print("Після clear():", lst)

def main():
    print("=== Тестування функцій списків ===")
    test_extend()
    test_append()
    test_insert()
    test_remove()
    test_sort()
    test_reverse()
    test_copy()
    test_clear()

if __name__ == "__main__":
    main()