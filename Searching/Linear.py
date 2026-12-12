n = int(input("Enter no. of element in list: "))
l = []
for i in range(n):
    el = int(input("Enter list element: "))
    l.append(el)
x = int(input("Enter number to search: "))
for i in l:
    if i == x:
        print("Number Found")
        break
else:
    print("Number not Found")