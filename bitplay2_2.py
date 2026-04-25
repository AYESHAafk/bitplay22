def odd(array):
    res=0
    for element in array:
        res=res^element
    return res

arr=[]
n=int(input("Enter array size: "))
while n:
    num=int(input("Enter number"))
    arr.append(num)
    n-=1

print(odd(arr))