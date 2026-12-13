#Program to calculate if number is disarium
def is_disarium(number):
    num_str=str(number)
    for i in range(1,101):
        digit_sum = sum(int(i)**(index +1) for index, i in enumerate(num_str))
    return digit_sum==number



result = is_disarium(n)
print("The disarium numbers till 100 are:",result)



