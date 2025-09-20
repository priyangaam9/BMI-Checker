#Write a program to calculate the BMI of a person?
mass = float(input("Enter your body mass: "))
height = float(input("Enter your height: "))
BMI = mass/(height**2)
print("Your BMI = ", BMI)

if BMI < 18.5:
    print("You are underweight")
elif BMI > 18.5 and BMI < 24.9:
    print("You are normal weight")
elif BMI > 24.9 and BMI < 29: 
    print("You are overweight")
elif BMI > 30 and BMI < 34.9:
    print ("You are obese")
else:
    print("You are extremely obese")