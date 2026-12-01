def calculate_consultation_Fee(age):
    if age<=0:
        print("age is negative")
    elif age<=12:
        print("consultation fee is 100")
    elif age<=59:
        print("conustation fee is 200")
    else:
        print("consulation fee is 120")    
age=int(input("enter the age:"))
print(f"the age is:{age}")
calculate_consultation_Fee(age);
      
      
      
    