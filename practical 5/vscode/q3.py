anual_interestt = 0.05
monthly_interest = anual_interestt/12

base = 100
total = 0
repetition = 10
month = "" 

print("{:10s}{:10s}".format("Month","Total"))
for count in range(repetition):
    total = (base + total) * (1 + monthly_interest)

    match (count +1)% 10:
        case 1:
            month = str(count +1) + "st"
        case 2:
            month = str(count +1) + "st"
        case 3:
            month = str(count +1) + "st"
        case _:
            month = str(count +1) + "st"

    print("{:10s}RM{:<10.2f}".format(month,total))