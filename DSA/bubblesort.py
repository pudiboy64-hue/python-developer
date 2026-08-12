a =[3,2,5,9,13,12,18,30,25,21]
b = len(a)
for i in range(b-1):
    swapped = False
    for j in range(b-i-1):
        if a[j]> a[j+1]:
            a[j],a[j+1] = a[j+1],a[j]
            swapped = True
    if not swapped:
        break        
print("sorted arrays are:",a)