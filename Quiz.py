n = float(input())
t = float(input())
BMI = n / (t ** 2)
if n < 20.0 or n > 300.0:
    print("Exception")
elif t < 1.0 or t > 2.5:
    print("Exception")
else:
    
    if BMI < 18.5:
        print("Underweight")
    elif BMI >= 18.5 and BMI <= 22.9:
        print("Normal")
    elif BMI >= 23.0 and BMI <= 24.9:
        print("Overweight")
    else:
        print("Obese")