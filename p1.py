first_number=int(input("enter first number"))
second_number=int(input("enter second number"))
if first_number>second_number:
    status="firstnumber is largest and secondnumber is smallest"
else :
    status="secondnumber is largest and firstnumber is smallest"
    average = (first_number+second_number)/2
print(f"status:{status}")
print(f"Average :{average}")
    
