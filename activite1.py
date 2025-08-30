medical_cause = input("Do you have a medical cause Y or N:")
atten = int(input("what is the attendane of people:"))

if medical_cause == "Y":
     print ("you are allowed")

else:
     if atten >= 75:
          print("you are allowed")   
     else:
          print("you are not allowed")     
     