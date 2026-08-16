print("WELCOME TO THE QUIZ WORLD\n QUIZ LOADING.....\n")

score = 0

print("\n Q.1 WHO IS THE PRIME MISNISTER OF INDIA?")

print("A. NARENDRA MODI")
print("B. AMIT SHAH")
print("C. XYZ")
print("D. POP")

a = input("ENTER YOUR ANSWER (A\B\C\D): ")

if a == "a":
   print("YOUR ANSWER IS CORRECT ✅")
   score +=1 
else:
   print("WRONG ANSWER ❌")

print("\n Q2. WHICH ELEMENT HAS THE HIGHEST MELTING POINT?")


print("A. IRON")
print("B. COBALT")
print("C. TUNGSTEN")
print("D. ALUMINIUM")

a = input("ENTER YOUR ANSWER (A\B\C\D): ")

if a == "c":
   print("YOUR ANSWER IS CORRECT ✅")
   score +=1 
else:
   print("WRONG ANSWER ❌")

print("\n Q3. WHICH IS THE WORLDS LARGEST DESERT?")



print("A. SAHARA")
print("B. ARABIAN")
print("C. ANTARTIC")
print("D. GLOBAL")

a = input("ENTER YOUR ANSWER (A\B\C\D): ")

if a == "a":
   print("YOUR ANSWER IS CORRECT ✅")
   score +=1 
else:
   print("WRONG ANSWER ❌")


print("\n Q4. WHAT IS THE CAPIRAL OF GREENLAND?")


print("A. OSLO")
print("B. NUUK")
print("C. REYKJAVIK")
print("D. HELSINKI")

a = input("ENTER YOUR ANSWER (A\B\C\D): ")

if a == "b":
   print("YOUR ANSWER IS CORRECT ✅")
   score +=1 
else:
   print("WRONG ANSWER ❌")

print("\n Q5. WHICH MUGHAL EMPEROR BUILT BULAND DARWAZA?")


print("A. SHAH JAHAN")
print("B. AURANGZEB")
print("C. HUMAYUN")
print("D. AKBAR")

a = input("ENTER YOUR ANSWER (A\B\C\D): ")

if a == "d":
   print("YOUR ANSWER IS CORRECT ✅")
   score +=1 
else:
   print("WRONG ANSWER ❌")


print("\n QUIZ IS COMPLETED!")
print(f"\n YOUR SCORE: {score}/5")


if score == 5:
    print("🏆 Excellent! You got all correct!")
elif score == 4:
    print("👏 Good job! You got 4 correct.")
elif score == 3:
    print("🙂 You got 3 correct. Keep practicing!")
elif score == 2:
    print("🙂 You got 2 correct. Keep practicing!")
elif score == 1:
    print("🙂 You got 1 correct. Keep practicing!")
else:
    print("😅 Better luck next time!")











