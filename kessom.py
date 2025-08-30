# отчет по расходам
Monday = int(input("введите расход дня(понидельник): "))
Tuesday = int(input("введите расход дня(вторник): "))
Wednesday = int(input("введите расход дня(среда): "))
Thursday = int(input("введите расход дня(четверг): "))
Friday = int(input("введите расход дня(пятница): "))
Saturday = int(input("введите расход дня(суббота): "))
Sunday = int(input("введите расход дня(воскресенье): "))

total = Monday + Tuesday + Wednesday + Thursday + Friday + Saturday + Sunday
average = round(total / 7, 1)

print("Общий расход за неделю", total)
print("Средний расход за неделю", average)
