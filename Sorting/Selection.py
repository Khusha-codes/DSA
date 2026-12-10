n = int(input("Enter no. of element in list: "))
l = []
for i in range(n):
    el = int(input("Enter list element: "))
    l.append(el)

# l = [8,2,9,12,3,7,4,6]

for i in range(len(l)):
    min = i
    for j in range(i+1,len(l)):
        if l[j] < l[min]:
            min = j
    temp = l[min]
    l[min] = l[i]
    l[i] = temp

print(l)