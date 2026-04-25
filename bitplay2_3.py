def find(n,array):
    xor1=0
    xor2=0

    for i in range(1,n+1):
        xor1^=i
    for element in array:
        xor2^=element
    return xor1^xor2

arr=[1,2,3,4,5,7,8,9]
n=9

print(find(n,arr))