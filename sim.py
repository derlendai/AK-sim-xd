import random
import time

class AKSimulator:
    def __init__(self):
        self.magazine_capacity = 30
        self.bullets = self.magazine_capacity
        self.misfire_chance = 0.05  # 5% шанс осечки

    def shoot(self):
        if self.bullets == 0:
            print("Магазин пуст! Перезарядите.")
            return False
        if random.random() < self.misfire_chance:
            print("Осечка! Попробуйте еще раз.")
            return False
        self.bullets -= 1
        print("Бах! Осталось патронов: ", self.bullets)
        return True

    def reload(self):
        print("Перезарядка...")
        time.sleep(2)  # Имитация времени перезарядки
        self.bullets = self.magazine_capacity
        print("Магазин полон:", self.bullets, "патронов")

    def status(self):
        print(f"Статус: {self.bullets}/{self.magazine_capacity} патронов в магазине")

def main():
    ak = AKSimulator()
    print("Симулятор автомата Калашникова")
    print("Команды: s - стрелять, r - перезарядить, t - статус, q - выход")

    while True:
        command = input("Введите команду: ").lower().strip()
        if command == 'q':
            print("Симуляция завершена.")
            break
        elif command == 's':
            ak.shoot()
        elif command == 'r':
            ak.reload()
        elif command == 't':
            ak.status()
        else:
            print("Неверная команда. Используйте: s, r, t или q.")

if __name__ == "__main__":
    main()
