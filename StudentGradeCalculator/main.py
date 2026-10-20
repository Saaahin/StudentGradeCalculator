gradees = []
summa = sum(gradees)
amo = len(gradees)
print ("----------\033[33mДобро пожаловать!\033[38m----------")
while True:
    print("\n\033[35m******Калкулятор для оценивание студента******")
    print("\t\033[32m[1] Ввести данные студента")
    print("\t[2] Добавить оценку")
    print("\t[3] Показать все оценки")
    print("\t[4] Рассчитать итоговый результат")
    print("\t[5] Выход")

    choice = input("\033[38mВыберите действие от 1-го до 5ти -  ").strip()

    if choice == "1":
        gradees.clear()
        name = input("Введите имя - ").capitalize()
        surname = input ("Введите фамилию - ").capitalize()
        age = int(input("\033[38mВведите возвраст - "))
        if name == "" or surname == '':
            print("\t\t\033[31mОШИБКА -  ТЕКСТ ПУСТЫМ ОСТАВИТЬ НЕЛЬЗЯ")
        elif  age < 5 or age > 100 :
            print ("\t\t\033[31mОШИБКА - ВВЕДИТЕ РЕАЛЬНЫЙ ВОЗВРАСТ")
        elif 5 <= age <= 100:
            print (f"\033[32mВаш профиль успешно зарегистрирован! \n Имя:{name} \n Фамилия:{surname} \n Возвраст: {age}")
        else:
            print("\t\tОШИБКА - ВВЕДИТЕ РЕАЛЬНЫЙ ВОЗВРАСТ")




    elif choice == "2":
        grade = int(input ('Введите балл оценки который вы хотите добавить от 1-го до 100-а --->  '))
        if grade == int and  grade < 1 or grade > 100:
            print ("\t\t\033[31mОШИБКА - БАЛЛ ПРЕВЗОШЕЛ ШКАЛУ!")
        else:
            gradees.append(grade)
            print (f"\t\t\033[32mОценка успешно добавлена! \n Ваши оценки: {gradees}")





        print (sum)
    elif choice == "3":
        print(f"Ваши оценки - {gradees}")
    elif choice == "4":
        summa = sum(gradees)
        amo = len(gradees)
        itoq = summa / amo
        print(f"Ваш итоговый результат - {itoq}")
        if itoq < 60:
            print ("Ваша оценка - F, Неудотворительно")
        elif 60 <= itoq <= 69.99:
            print ("Ваша оценка - D, Слабо")
        elif 70 <= itoq <= 79.99:
            print ("Ваша оценка - C, Удотворительно ")
        elif 80 <= itoq <= 89.99:
            print ("Ваша оценка - B, Хорошо")
        elif 90 <= itoq <= 100:
            print ("Ваша оценка - A, Отлично")
    elif choice == "5":
        print("\t\tВыход из программы!")
        break
    else:
        print("\t\t\033[31mНадо ввести число 1-5!!!")