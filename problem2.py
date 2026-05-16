string=input().lower().replace(" ","")
rev=string[::-1]
flag=False
if string==rev:
    flag=True
print(flag)