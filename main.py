def calculate_bmi(Weight_kg, height_cm):
    height_m = height_cm/100


    if height_m ==0:
        print("height cannot be zero.")
        return

    bmi = Weight_kg/(height_m ** 2)


    if bmi <18.5:
        category = "underweight"
    elif bmi < 25:
        category = "Normal"
    else:
        category = "Obese"


        
    Weight_text = f"{Weight_kg:.1f}kg"
    height_text = f"{round(height_cm)}cm"
    bmi_text = f"BMI={bmi:.1f}"


    print("Results:")
    print(f"Weight:{Weight_text}")
    print(f"Height:{height_text}")
    print(bmi_text)
    print(f"Category:{category}")

try:
    Weight = float(input("Enter weight in kg: "))
    height = float(input("Enter height in cm: "))
    calculate_bmi(Weight, height)

except ValueError:
  print("Please enter valid numeric inputs.")