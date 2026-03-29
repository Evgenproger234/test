a = int(input())
print(a)
a = str(a)
b = list(a)
n = ""
v = len(b)
count = 0
i = -1
while i >= -len(b) :
    if count != 3:
        count += 1
        n += b[i]
        i += -1
    else:
        n += ","
        count = 0
b = list(n)
n = ""
for i in range(len(b) - 1, -1, -1):
    n += b[i]
c = float(n)
print(c)
