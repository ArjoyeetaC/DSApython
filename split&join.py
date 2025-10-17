#splitting a string
str= "a-b-c"
print(str.split("-"))

#joining
str= "a-b-c"
s=str.split("-")
print('After Splitting',s)

result="-".join(s)
print(result)