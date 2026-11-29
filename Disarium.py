# Program to calculate if a given number is diasarium or not
n = int(input("Enter any number:"))
def is_diasarium(n):
    temp1=n
    temp2=n
    length = 0
    result = 0
    while temp1!= 0:
        a = temp1%10
        length+=1
        temp1 = temp1//10
    counter = length
    for i in range(1,length+1):
        b = temp2%10
        result += b**counter
        counter -= 1
        temp2 = temp2//10
    if n == result :
       return True
    else:
       return False
if is_diasarium(n):
    print("The given number",n,"is diasarium")
else:
    print("The given number",n,"is not diasarium")



