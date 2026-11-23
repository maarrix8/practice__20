# Вход: pages (int) — целое неотрицательное число страниц
# Выход: str — "А", "Б" или "Одинаково"
# 1. Посчитать стоимость по тарифу А: 100 + pages * 10
# 2. Посчитать стоимость по тарифу Б: pages * 15
# 3. Если стоимость А меньше Б — вернуть "А"
# 4. Если стоимость Б меньше А — вернуть "Б"
# 5. Иначе вернуть "Одинаково"

def best_plan(pages):
    a = 100 + 10 * pages
    b = 15 * pages
    if a < b:
        return "А",a
    elif b < a:
        return "Б",b
    else:
        return "Одинаково",a,b
print(best_plan(10)) 
print(best_plan(20)) 
print(best_plan(30))  
print(best_plan(0)) 
print()