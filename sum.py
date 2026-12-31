import re
add=0
x=open('data.txt')
for lines in x:
    line = lines.rstrip()
    y=re.findall('[0-9]+',line)
    print(y)
    for x in range(0,len(y)):
        a = int(y[x])
        add = add+a
print(add)