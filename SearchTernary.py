def ternarySearch(a,key):
    l=0
    r=len(a)-1
    while l<=r:
        m1=l+(r-l)//3
        m2=r-(r-l)//3
        if key==a[m1]:
            return m1
        elif key==a[m2]:
            return m2
        elif key<a[m1]:
            r=m1-1
        elif key>a[m2]:
            l=m2+1
        else:
            l=m1+1
            r=m2-1
    return -1
a=[10,20,30,40,50,60,70,80,90]
key=10
res=ternarySearch(a,key)
if res!=-1:
    print(f" position of {key} is {res+ 1}")
else:
    print("ELEMENT NOT FOUND !")
