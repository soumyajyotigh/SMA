n=int(input("Enter a number: "))
c=int(input("Enter choice 1 OR 2 OR 3 OR 4: "))
if(c==1):
  if(n%2==0):
    print("even")
  else:
    print("odd")
elif(c==2):
  if(n<0):
    print("negative")
  elif(n>0):
    print("positive")
  else:
    print("num is zero")
elif(c==3):
  print(n/5)
elif(c==4):
  print(n*n)
else:
  print("error")