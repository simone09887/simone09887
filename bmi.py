#BMI = peso (kg) / altezza al quadrato (cm)
name = input("please insert your name: ")
weight = float(input("put here your weight: "))
height = float(input("put here your height (use . for decimals, es. 1.75):  "))

def BMI(weight, height):

  return weight / (height **2)

#calcolo finale
bmi_total = BMI(weight, height)
print(f'gentle {name},your current BMI is: {bmi_total:.2f}')


