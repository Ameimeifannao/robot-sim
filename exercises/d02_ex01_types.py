import math
# d02_ex01_types.py
# 2026-12-03  D2 练习：变量、类型、f-string
# 在下面接着写代码，别删上面这三行

# ---- 练习----
name = "阿槑"
age = 22
height = 1.75
print(f"{name}今年{age}岁，身高{height}米")

# ---- 1 ----
name = "阿槑"
age = 22
major = "数学"
print(f"{name}的年龄是{age}岁,专业是{major}")
 
# ---- 2 ----
a = 3.1415926
print(f"{a:.2f}")


# ---- 3 ----
b = 15
print(type(b))
c = str(b)
print(f"我今年"+c+"岁了")


# ---- 4 ----
r = input("输入半径")
d = float(r)*2*math.pi
print(f"半径{r}的圆周长是{d:.2f}")

# ---- 5 ----
[h,w] = [input("输入身高（米）"),input("输入体重（KG）")]
h = float(h)
w = float(w)
print(f"BMI是{w/(h**2):.1f}")