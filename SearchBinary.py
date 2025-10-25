def BinarySearch(a,key):
    l=0
    r=len(a)-1
    while l<=r:
        m=(l+r)//2
        if a[m]==key:
            return m
        elif key<a[m]:
            r=m-1
        else:
            l=m+1
    return -1

a=[10,20,30,40,50,60,70,80,88,89,90]
res=BinarySearch(a,80)
if res!=-1:
    print("Element found at ",res+1," position")
else:
    print("Element Not found")