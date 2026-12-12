import time
balance = 0
password = 1256
kopilka = 0

while True:
  pas = int(input("Введите пароль: "))
  if pas == password:
    print("Пароль введен верно!")
    print(" ")
    print("===== МОЙ БАНКОМАТ =====")
    print("1. Посмотреть баланс")
    print("2. Положить деньги")
    print("3. Снять деньги")
    print("4. Выйти")
    print("5. Копилка целей")
    
    d = int(input("Выберите действие: "))  
    if d == 4:
        print("Вы вышли из банкомата")
        break
    elif d == 5:
       c = int(input("Сколько денег вы хотите положить в копилку? "))
       if c > balance:
          print("Недостаточно средств на счету")
          c = 0
          time.sleep(1)
          continue
       elif c <= balance:
          kopilka+=c
          print("Деньги успешно переведены в копилку целей!")
          c = 0
          time.sleep(1)
       else:
          continue

    elif d == 2:
        a = int(input("Сколько денег вы хотите положить? "))
        balance+=a
        print("Деньги успешно переведены на ваш счет! ", balance)
        print(" ")
    elif d == 1:
        print("Ваш баланс: ",balance)
        print(" ")
        time.sleep(1)
    elif d == 3:
        b = int(input("Сколько денег вы хотите снять? "))
        if b > balance:
            print("У вас нету столько денег на балансе")
        else:
            balance-=b
            print("Деньги успешно сняты со счета! ", balance)
            print(" ")
    else:
        continue

  
  else:
    print("Пароль введен не верно")