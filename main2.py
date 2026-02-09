weight =float(input ("enter your weight:  "))
height =float(input("enter your height:  "))

BMI=weight/(height*height)

if BMI<18.5:
    print(f"your BMI is {BMI}\n you are underweight")
elif BMI>18.5 and BMI<25:
    print(f"your BMI is {BMI}\n  you are normal")
elif BMI<=29.9:
    print(f"your BMI is {BMI}\n you are overweight")

else:
    print(f"your BMI is {BMI}\n you are obese")