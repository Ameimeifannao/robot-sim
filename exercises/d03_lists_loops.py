# ---- 练习 ----
a = [3, 7, 12, 5, 20, 8]
print(a[0])
print(a[-1])
print(a[1:3])
print(len(a))
a.append(99)
print(a)
a[2] = 0
print(a)
del a[0]
print(a)
print(12 in a)

for i in range(2,11,3):
    print(i)

for i, x in enumerate(a):
    print(x, i)

# ---- 脚本1：打印 1-100 的偶数 ----
for i in range(1,101,2):
    print(i+1)

A =	[3, 7, 12, 5, 20, 8]		
B =	[-4, -20, -15, -6, -9]		
C =	[100, 2, 33, 47, 8, 61, 5]	
# ---- 脚本2：求和 ----

a = 0
b = 0
c = 0
for i in A:
    a = a + i
print(a)
for j in B:    
    b = b + j
print(b)
for k in C:
    c = c + k
print(c)

# ---- 脚本3：找最大值（不准用 max） ----

best = C[0] 

for i in C:
    if i > best:
        best = i
        
print(best)