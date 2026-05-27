num = int(input("Enter a number: "))
digits = len(str(num))
resultnum = 0
while num > 0:
    digit = num % 10
    resultnum += digit ** digits
    num //= 10
if resultnum == num:
    print("Armstrong number")
else:    
    print("Not an Armstrong number")