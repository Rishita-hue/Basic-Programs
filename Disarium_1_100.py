#Program to calculate if number is disarium
def is_disarium(number):
    num_str=str(number)
    digit_sum = sum(int(i)**(index +1) for index, i in enumerate(num_str))
    return digit_sum==number

result=[]
for i in range(1,101):
   if  is_disarium(i):
      result.append(i)
print("The disarium number are",result)

   


