l = [8,2,9,12,3,7,4,6]

for i in range(1,len(l)):
    for j in range(i-1,-1,-1):
        if l[i] <  l[j]:
            l[i],l[j] = l[j],l[i]
            i-=1
        else:
            break

print(l)