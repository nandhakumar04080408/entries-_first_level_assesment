string=input().lower().split(" ")
st=list(string)
index=0
c=0
c_array=[]
if len(st)==1:
    print(st[0])
else:
   for i in st:
     v=st.count(i)
     c=max(c,v)
     c_array.append(c)
   m1=max(c_array)
   index=c_array.index(m1)
   print(st[index])