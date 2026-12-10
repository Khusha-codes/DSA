# n = int(input("Enter no. of element in list: "))
# lst = []
# for i in range(n):
#     el = int(input("Enter list element: "))
#     lst.append(el)
lst = [8,2,9,12,3,7,4,6]
for i in range(len(lst)):
    swap = False
    for j in range((len(lst)-i-1)):
        if lst[j] > lst[j+1]:
            lst[j],lst[j+1] = lst[j+1],lst[j]
            swap = True
    if swap == False:
        break

print(lst)