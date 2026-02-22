#first example 
lowest = min(5, 10, 25)
highest = max(5, 10, 25)
print(lowest)   # Выведет: 5
print(highest)  # Выведет: 25


#second example

# Превращаем -7.25 в положительное расстояние
deviation = -7.25
clean_value = abs(deviation)
print(clean_value) # Выведет: 7.25

#third example

# 4 возводим в степень 3 (4 * 4 * 4)
result = pow(4, 3)
print(result) # Выведет: 64 (целое число)


#fourth example

import math
# Находим радиус как корень из числа
radius = math.sqrt(64) 
# Рассчитываем длину окружности (2 * pi * r)
circumference = 2 * math.pi * radius

print(radius)    
print(circumference)



#fifth example


import math
value = 1.4
upper = math.ceil(value)
lower = math.floor(value)

print(upper) 
print(lower)