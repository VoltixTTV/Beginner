import random

score = 0

for question in range(10):
    num1 = random.randint(1, 2000)
    num2 = random.randint(1, 2000)

    answer = int(input(f"Question {question + 1}: What is {num1} + {num2}? "))

    if answer == num1 + num2:
        print("Goodboy!\n")
        score += 1

    else:
        print(f"Incorrect dumbass! The answer was {num1 + num2}\n")

    
    
print(f"You scored {score}/10")

        
                       