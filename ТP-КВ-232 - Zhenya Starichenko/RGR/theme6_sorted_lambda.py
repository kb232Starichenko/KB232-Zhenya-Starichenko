def sort_by_name(students):
    """Сортує список студентів за іменем (зростання)."""
    return sorted(students, key=lambda s: s["name"])

def sort_by_grade(students):
    """Сортує список студентів за оцінкою (зростання)."""
    return sorted(students, key=lambda s: s["grade"])

def sort_by_name_desc(students):
    """Сортує список студентів за іменем (спадання)."""
    return sorted(students, key=lambda s: s["name"], reverse=True)

def sort_by_grade_desc(students):
    """Сортує список студентів за оцінкою (спадання)."""
    return sorted(students, key=lambda s: s["grade"], reverse=True)

def main():
    # Невідсортований список словників
    students = [
        {"name": "Zak", "grade": 75},
        {"name": "Bob", "grade": 90},
        {"name": "Emma", "grade": 82},
        {"name": "Jon", "grade": 68},
        {"name": "Alice", "grade": 95},
    ]

    print("=== Початковий (невідсортований) список ===")
    for s in students:
        print(f"  {s['name']}: {s['grade']}")

    print("\n=== Сортування за іменем (lambda: s['name']) ===")
    for s in sort_by_name(students):
        print(f"  {s['name']}: {s['grade']}")

    print("\n=== Сортування за оцінкою (lambda: s['grade']) ===")
    for s in sort_by_grade(students):
        print(f"  {s['name']}: {s['grade']}")

    print("\n=== Сортування за іменем (спадання, reverse=True) ===")
    for s in sort_by_name_desc(students):
        print(f"  {s['name']}: {s['grade']}")

    print("\n=== Сортування за оцінкою (спадання, reverse=True) ===")
    for s in sort_by_grade_desc(students):
        print(f"  {s['name']}: {s['grade']}")

if __name__ == "__main__":
    main()