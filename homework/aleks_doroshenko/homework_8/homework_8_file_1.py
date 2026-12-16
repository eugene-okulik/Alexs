import random

salary = int(input())
bonus = random.choice([False, True])
rand_bonus = random.randrange(1, 1000)
total_salary = salary + rand_bonus

if bonus == True:
    total_salary = salary + rand_bonus
else:
    total_salary = salary

print(bonus)
print(rand_bonus)
print(total_salary)
