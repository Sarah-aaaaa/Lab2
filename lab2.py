print ("ET0735 (DevOps) - Lab2 - Introduction to python")
def calculate_bmi(height, weight):
    print("Height =" + str(height))
    print("Weight =" + str(weight))
    #add code to calculate bmi
    bmi = weight/(height*height)
    #add code here to display calculate bmi
    print("BMI =" + str(bmi))
    if (bmi<18.5):
        print("Underweight")
    elif (bmi<=25.0):
        print("Normal weight")
    else:
        print("overweight")
calculate_bmi(weight=57, height=1.73)
