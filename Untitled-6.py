# %%
import math

def power(n: float, p: int = 2) -> float:
    """Підносить n до степеня p. Використовується для розрахунку дисперсії."""
    try:
        return float(n ** p)
    except OverflowError:
        return float('inf')

def zero_smaller(a: int, b: int) -> tuple[int, int]:
    """Присвоює меншому з двох чисел 0. Корисно для відсікання шумів."""
    if a < b:
        a = 0
    else:
        b = 0
    return a, b

class Distance:
    """Клас, що представляє 'відстань' (відхилення) транзакції від норми."""
    def __init__(self, value: float):
        if value < 0:
            raise ValueError("Відстань не може бути від'ємною.")
        self.value = value

    def __repr__(self):
        return f"Distance({self.value:.2f})"

def get_max_distance(d1: Distance, d2: Distance) -> Distance:
    """Повертає об'єкт Distance з найбільшим значенням."""
    return d1 if d1.value > d2.value else d2

class FinancialTransaction:
    def __init__(self, tx_id: str, amount: float, expected_mean: float):
        self.tx_id = tx_id
        if amount <= 0:
            raise ValueError(f"Сума транзакції {tx_id} має бути додатною.")
        self.amount = amount
        self.deviation = Distance(power(abs(amount - expected_mean), 2))

class AnomalyDetector:
    def __init__(self, critical_threshold: float):
        self.threshold = Distance(critical_threshold)

    def process_transaction(self, tx: FinancialTransaction):
        print(f"\nАналіз транзакції {tx.tx_id}:")
        print(f" - Сума: {tx.amount}")
        print(f" - Квадратичне відхилення: {tx.deviation}")

        largest = get_max_distance(tx.deviation, self.threshold)
        
        if largest == tx.deviation:
            print(">>> СТАТУС: АНОМАЛІЯ ВИЯВЛЕНА (перевищено поріг)")
        else:
            print(">>> СТАТУС: Нормальна операція")

def main():
    print("=== Система моніторингу фінансових аномалій ===\n")
    
    try:
        print("--- Налаштування системи ---")
        user_n = float(input("Введіть тестове число для перевірки power(): "))
        print(f"Квадрат числа {user_n} = {power(user_n)}")
        x, y = 10, 5
        x, y = zero_smaller(x, y)
        print(f"Результат zero_smaller(10, 5): x={x}, y={y}")
        detector = AnomalyDetector(critical_threshold=10000.0)
        t1 = FinancialTransaction("TX_OK_01", 150.0, 100.0) 
        detector.process_transaction(t1)
        t2 = FinancialTransaction("TX_FRAUD_99", 500.0, 100.0) 
        detector.process_transaction(t2)

    except ValueError as e:
        print(f"\nКРИТИЧНА ПОМИЛКА ДАНИХ: {e}")
    except Exception as e:
        print(f"\nНепередбачена помилка: {e}")

if __name__ == "__main__":
    main()


