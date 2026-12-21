import requests

API_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"
SUPPORTED = ("EUR", "USD", "PLN")

def get_rates():
    """Отримує курс валют з API НБУ. Повертає dict {код: курс}."""
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        rates = {}
        for item in data:
            if item.get("cc") in SUPPORTED:
                rates[item["cc"]] = item["rate"]
        return rates
    except requests.RequestException as e:
        print("Помилка запиту до API НБУ:", e)
        return None
    except (ValueError, KeyError) as e:
        print("Помилка обробки даних API:", e)
        return None

def convert(amount, currency, rates):
    """Конвертує суму у гривні за курсом."""
    if currency not in rates:
        return None
    return amount * rates[currency]

def main():
    print("=== Конвертер валют (НБУ) ===")
    print("Доступні валюти:", ", ".join(SUPPORTED))

    rates = get_rates()
    if not rates:
        print("Не вдалося отримати курси валют. Перевірте інтернет-з'єднання.")
        return

    print("\nПоточні курси НБУ:")
    for cur in SUPPORTED:
        if cur in rates:
            print(f"  1 {cur} = {rates[cur]:.4f} UAH")

    while True:
        currency = input("\nВведіть валюту (EUR/USD/PLN) або 'x' для виходу: ").strip().upper()
        if currency in ("X", "EXIT"):
            print("Вихід із програми.")
            break
        if currency not in SUPPORTED:
            print("Помилка: підтримуються лише EUR, USD, PLN.")
            continue

        raw = input("Введіть суму: ").strip().replace(",", ".")
        try:
            amount = float(raw)
        except ValueError:
            print("Помилка: введіть коректне число.")
            continue

        if amount < 0:
            print("Помилка: сума не може бути від'ємною.")
            continue

        result = convert(amount, currency, rates)
        if result is None:
            print("Помилка: курс для валюти не знайдено.")
        else:
            print(f"{amount:.2f} {currency} = {result:.2f} UAH")

if __name__ == "__main__":
    main()