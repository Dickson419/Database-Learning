import random

users = ["name","name 2","name 3","name 4"]

random_number = random.randint(0,3) #this will be a random number
random_name = random.choice(users)


print(users[random_number])
print(random_name)



