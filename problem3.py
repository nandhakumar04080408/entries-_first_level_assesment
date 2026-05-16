string=input().lower().split(" ")
st=list(string)
c=0
if len(st)==1:
    print(st[0])
else:
   for i in st:
     v=st.count(i)
     c=max(c,v)
   print(st[c])
