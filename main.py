from sqlalchemy import create_engine, text

DATABASE_URL = 'postgresql+psycopg2://postgres:zxc@localhost:5432/test_db'
engine = create_engine(DATABASE_URL, echo=False)

def print_menu():
    print("\n=== МЕНЮ УПРАВЛЕНИЯ ===")
    print("1. Добавить автовладельца")
    print("2. Добавить машину")
    print("3. Вывести список всех автовладельцев")
    print("4. Вывести список всех машин")
    print("5. Удалить владельца")
    print("6. Удалить машину")
    print("7. Найти владельца по имени")
    print("8. Найти все машины по году выпуска")
    print("0. Выход")
    print("=======================")

def main():
    while True:
        print_menu()
        choice = input("Выберите пункт меню: ").strip()

        if choice == '1':
            name = input("Введите имя владельца: ")
            age = int(input("Введите возраст владельца: "))
            
        elif choice == '2':
            pass
            
        elif choice == '3':
            pass
            
        elif choice == '4':
            pass
            
        elif choice == '5':
            owner_id = int(input("Введите ID владельца для удаления: "))
            pass
            
        elif choice == '6':
            car_id = int(input("Введите ID машины для удаления: "))
            pass
            
        elif choice == '7':
            name_pattern = input("Введите имя владельца для поиска: ")
            pass
            
        elif choice == '8':
            year = int(input("Введите год выпуска для поиска машин: "))
            pass
            
        elif choice == '0':
            print("Выход из программы.")
            break
        else:
            print("Неверный ввод. Попробуйте еще раз.")

if __name__ == '__main__':
    main()
