def linearSearch(a,key):
    for i in range(len((a))):
        if a[i]==key:
            return i
    return -1

a=[54,26,89,15,2,35,48,78,62,98,54,75]
res=linearSearch(a,2)
if res!=-1:
    print("Element found at position : ",res+1)
else:
    print("Element Not Found")