f= open ("test.text","w")
f.write("hello world")
f.close()
print("file created !")


f=open ("test.text","r")
constant =f.read()
print(constant)
f.close()