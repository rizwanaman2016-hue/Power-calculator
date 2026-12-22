print("By Rizwan")
print("="*30)
print("Power calculator")
print("="*30)
base_number = int(input("Enter base number:"))
Power = int(input("Enter the Power number:"))
result = 1
for i in range(1, Power + 1):
    r = result * base_number
    result = r 
print("The result is:",result)
print("base is:",base_number)
print("power is:",Power)
input()