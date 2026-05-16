arr=list(map(int,input().split()))
target=int(input())
output=[]
for i in range(0,len(arr)):
    sub=[]
    flag=False
    for j in range(i+1,len(arr)):
        if(arr[i]+arr[j]==target):
            sub.append(arr[i])
            sub.append(arr[j])
            flag=True
    if(flag):
        occ=output.count(sub)
        if(occ>=1):
            continue
        else:
          output.append(sub)
print(output)