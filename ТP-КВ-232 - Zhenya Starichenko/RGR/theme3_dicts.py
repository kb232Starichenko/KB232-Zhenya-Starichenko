def test_update():
    print("\n--- update() ---")
    d = {"a": 1, "b": 2}
    print("До:", d)
    d.update({"c": 3})
    print("Після update({'c': 3}):", d)

def test_keys():
    print("\n--- keys() ---")
    d = {"a": 1, "b": 2, "c": 3}
    print("Словник:", d)
    print("Ключі:", list(d.keys()))

def test_values():
    print("\n--- values() ---")
    d = {"a": 1, "b": 2, "c": 3}
    print("Словник:", d)
    print("Значення:", list(d.values()))

def test_items():
    print("\n--- items() ---")
    d = {"a": 1, "b": 2, "c": 3}
    print("Словник:", d)
    print("Пари (ключ, значення):", list(d.items()))

def test_del():
    print("\n--- del ---")
    d = {"a": 1, "b": 2, "c": 3}
    print("До:", d)
    del d["a"]
    print("Після del d['a']:", d)

def test_clear():
    print("\n--- clear() ---")
    d = {"a": 1, "b": 2}
    print("До:", d)
    d.clear()
    print("Після clear():", d)

def main():
    print("=== Тестування функцій словників ===")
    test_update()
    test_keys()
    test_values()
    test_items()
    test_del()
    test_clear()

if __name__ == "__main__":
    main()