list1=["apple","orange", 2.24, False]
list2=["carrot","waterleaf", True, 6]

for x in list2:
   list1.append(x)
print(list1)


def secondlargest(*number):
    numbers=list(set(number))

    numbers.sort(reverse= True)
    return numbers[1]
digit=secondlargest(3,4,3)
print(digit)