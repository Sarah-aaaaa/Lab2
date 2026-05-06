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
        return -1
    elif (bmi<=25.0):
        print("Normal weight")
        return 0 
    else:
        print("overweight")
        return 1
calculate_bmi(weight=57, height=1.73)