print("======================================")
print("      Welcome to the Computer Quiz     ")
print("======================================")

name = input("Enter your name: ")
print("\nHello " + name + "! Get ready for the computer quiz...\n")

playing = input("Do you want to play? (yes/no): ")
if playing.lower() != "yes":
    quit()

print("\nGreat! Let's begin...\n")
score = 0

answer = input("1. What does CPU stand for? ")
if answer.lower() == "central processing unit":
    print("Correct!\n")
    score += 1
else:
    print("Wrong answer.\n")

answer = input("2. What does SDLC stand for? ")
if answer.lower() == "software development life cycle":
    print("Correct!\n")
    score += 1
else:
    print("Wrong answer.\n")

answer = input("3. What does UML stand for? ")
if answer.lower() == "unified modeling language":
    print("Correct!\n")
    score += 1
else:
    print("Wrong answer.\n")

answer = input("4. What does API stand for? ")
if answer.lower() == "application programming interface":
    print("Correct!\n")
    score += 1
else:
    print("Wrong answer.\n")

answer = input("5. What does OOP stand for? ")
if answer.lower() == "object oriented programming":
    print("Correct!\n")
    score += 1
else:
    print("Wrong answer.\n")

answer = input("6. What does IDE stand for? ")
if answer.lower() == "integrated development environment":
    print("Correct!\n")
    score += 1
else:
    print("Wrong answer.\n")

answer = input("7. What does HTML stand for? ")
if answer.lower() == "hypertext markup language":
    print("Correct!\n")
    score += 1
else:
    print("Wrong answer.\n")

answer = input("8. What does CSS stand for? ")
if answer.lower() == "cascading style sheets":
    print("Correct!\n")
    score += 1
else:
    print("Wrong answer.\n")

answer = input("9. What does HTTP stand for? ")
if answer.lower() == "hypertext transfer protocol":
    print("Correct!\n")
    score += 1
else:
    print("Wrong answer.\n")

answer = input("10. What does SQL stand for? ")
if answer.lower() == "structured query language":
    print("Correct!\n")
    score += 1
else:
    print("Wrong answer.\n")

print("======================================")
print(f"   Quiz Finished, {name}!")
print(f"   Your Final Score: {score}/10")
print("======================================")

if score == 10:
    print("Outstanding! You’re a tech genius!")
elif score >= 7:
    print("Great work! You clearly know your stuff.")
elif score >= 4:
    print("Not bad. Keep studying and you’ll get there.")
else:
    print("Don’t give up. Every expert started as a beginner.")
