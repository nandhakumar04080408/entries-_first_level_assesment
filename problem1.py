arr=list(map(int,input().split()))
arr.sort()
second_largest=arr[-2]
c=0
for i in  arr:
    if i==second_largest:
        c+=1
        
if(c==len(arr)):
    print(-1)
else:
    print(second_largest)