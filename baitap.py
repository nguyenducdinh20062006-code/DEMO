# Bài 012 – Vẽ lưu đồ tính x⁶ với 3 phép nhân
x = float(input("Nhập x: "))
A = x * x      # x^2
B = A * A      # x^4
C = A * B      # x^6
print("x^6 =", C)




# Bài 013 – Tính x⁷ với 4 phép nhân
x = float(input("Nhập x: "))
A = x*x
B = A*A
C = A*B
D = C*x
print("x^7 =", D)


# Bài 014 – Tính x³² với 5 phép nhân
x = float(input("Nhập x: "))
A = x*x
B = A*A
C = B*B
D = C*C
E = D*D
print("x^32 =", E)



# Bài 015 – Tính x⁶⁴ với 6 phép nhân
x = float(input("Nhập x: "))

A = x*x        # 1
B = A*A        # 2
C = B*B        # 3
D = C*C        # 4
E = D*D        # 5
F = E*E        # 6

print("x^64 =", F)





# Bài 016 – Tính x⁹ với 4 phép nhân
x = float(input("Nhập x: "))

A = x*x
B = A*A
C = B*B
D = C*x

print("x^9 =", D)






# Bài 017 – Tính x¹¹ với số phép nhân tối thiểu
x = float(input("Nhập x: "))

A = x * x        # x^2
B = A * x        # x^3
C = B * A        # x^5
D = C * C        # x^10
E = D * x        # x^11

print("x^11 =", E)





# Bài 018 – Tính x¹² với số phép nhân tối thiểu
x = float(input("Nhập x: "))

A = x * x        # x^2
B = A * A        # x^4
C = B * B        # x^8
D = C * B        # x^12

print("x^12 =", D)




# Bài 019 – Tính x¹³ với số phép nhân tối thiểu
x = float(input("Nhập x: "))

A = x * x        # x^2
B = A * x        # x^3
C = B * B        # x^6
D = C * C        # x^12
E = D * x        # x^13

print("x^13 =", E)




# Bài 020 – Tính x¹⁴ với số phép nhân tối thiểu
x = float(input("Nhập x: "))

A = x * x        # x^2
B = A * A        # x^4
C = B * B        # x^8
D = C * B        # x^12
E = D * A        # x^14

print("x^14 =", E)




# Bài 021 – Tính x¹⁵ với số phép nhân tối thiểu
x = float(input("Nhập x: "))

A = x * x        # x^2
B = A * x        # x^3
C = A * B        # x^5
D = C * C        # x^10
E = D * B        # x^15

print("x^15 =", E)




# 01.03 – CHỮ SỐ HÀNG ĐƠN VỊ – CHỤC – TRĂM
# Bài 022. Tìm chữ số hàng đơn vị của số nguyên dương n
n = int(input("Nhập n: "))
dv = n % 10
print("Chữ số hàng đơn vị =", dv)




# Bài 023. Tìm chữ số hàng chục của số nguyên dương n
n = int(input("Nhập n: "))
chuc = (n // 10) % 10
print("Chữ số hàng chục =", chuc)




# Bài 024. Tìm chữ số hàng trăm của số nguyên dương n
n = int(input("Nhập n: "))
tram = (n // 100) % 10
print("Chữ số hàng trăm =", tram)




# 01.04 – HOÁN VỊ (SWAP)
# Bài 025. Hoán vị hai giá trị của hai số nguyên a và b (dùng biến tạm)
a = int(input("Nhập a: "))
b = int(input("Nhập b: "))

temp = a
a = b
b = temp

print("Sau khi hoán vị: a =", a, ", b =", b)




# Bài 026. Hoán vị hai số nguyên a và b mà không dùng biến trung gian
a = int(input("Nhập a: "))
b = int(input("Nhập b: "))

a = a + b
b = a - b
a = a - b

print("Sau khi hoán vị: a =", a, ", b =", b)




# 01.05 – VÒNG LẶP CƠ BẢN
# Bài 027. Tính S(n) = 1 + 2 + 3 + … + n
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += i

print("S(n) =", S)




# Bài 028. Tính S(n) = 1² + 2² + 3² + … + n²
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += i*i

print("S(n) =", S)




# Bài 029. Tính S(n) = 1 + 1/2 + 1/3 + … + 1/n
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += 1/i

print("S(n) =", S)




# Bài 030. Tính S(n) = 1/2 + 1/4 + … + 1/(2n)
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += 1 / (2 * i)

print("S(n) =", S)




# Bài 031. Tính S(n) = 1 + 1/3 + 1/5 + … + 1/(2n + 1)
n = int(input("Nhập n: "))

S = 0
for i in range(0, n+1):
    S += 1 / (2*i + 1)

print("S(n) =", S)





# Bài 032. Tính S(n) = 1/(1×2) + 1/(2×3) + … + 1/(n×(n+1))
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += 1 / (i * (i + 1))

print("S(n) =", S)




# Bài 033. Tính S(n) = 1/2 + 2/3 + … + n/(n+1)
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += i / (i + 1)

print("S(n) =", S)




# Bài 034. Tính S(n) = 1/2 + 3/4 + 5/6 + … + (2n−1)/(2n)
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += (2*i - 1) / (2*i)

print("S(n) =", S)




# Bài 035. Tính T(n) = 1 × 2 × 3 × … × n (tính giai thừa)
n = int(input("Nhập n: "))

T = 1
for i in range(1, n+1):
    T *= i

print("T(n) =", T)




# Bài 036. Tính T(x, n) = xⁿ
x = float(input("Nhập x: "))
n = int(input("Nhập n: "))

T = 1
for _ in range(n):
    T *= x

print("x^n =", T)




# Bài 037. Tính S(n) = 1³ + 2³ + 3³ + … + n³
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += i**3

print("S(n) =", S)





# Bài 038. Tính S(n) = 1⁴ + 2⁴ + 3⁴ + … + n⁴
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += i**4

print("S(n) =", S)




# Bài 039. Tính S(n) = (1 + 1/1²)(1 + 1/2²)…(1 + 1/n²)
n = int(input("Nhập n: "))

S = 1
for i in range(1, n+1):
    S *= (1 + 1/(i*i))

print("S(n) =", S)




# Bài 040. Tính S(n) = 1·2 + 2·3 + 3·4 + … + n(n+1)
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += i * (i + 1)

print("S(n) =", S)




# Bài 041. Tính S(n) = 1·2·3 + 2·3·4 + … + n(n+1)(n+2)
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += i * (i + 1) * (i + 2)

print("S(n) =", S)





# Bài 042. Tính S(n) = 1/(1·2) + 1/(2·3) + … + 1/(n(n+1))
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += 1 / (i * (i + 1))

print("S(n) =", S)




# Bài 043. Tính S(n) = 1/(1·2·3) + 1/(2·3·4) + … + 1/(n(n+1)(n+2))
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += 1 / (i * (i + 1) * (i + 2))

print("S(n) =", S)




# Bài 044. Tính S(n) = 1/(1·2·3·4) + 1/(2·3·4·5) + … + 1/(n(n+1)(n+2)(n+3))
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += 1 / (i * (i + 1) * (i + 2) * (i + 3))

print("S(n) =", S)





# Bài 045. Tính S(n) = 1/(√1 + √2) + 1/(√2 + √3) + … + 1/(√n + √(n+1))
import math

n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += 1 / (math.sqrt(i) + math.sqrt(i + 1))

print("S(n) =", S)





# Bài 046.
import math

n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += 1 / ((i+1) * math.sqrt(i) + math.sqrt(i+1))

print("S(n) =", S)




# Bài 047. Tính S(n)
import math

n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += math.sqrt(1 + 1/(i*i) + 1/((i+1)*(i+1)))

print("S(n) =", S)





# Bài 048. Tính S(x, n) = x(x+1)(x+2)…(x+n)
x = int(input("Nhập x: "))
n = int(input("Nhập n: "))

S = 1
for i in range(n+1):
    S *= (x + i)

print("S(x,n) =", S)




# 01.06 – ƯỚC SỐ CỦA SỐ NGUYÊN
# Bài 049. Liệt kê tất cả ước số của n
n = int(input("Nhập n: "))

print("Các ước số của n:")
for i in range(1, n+1):
    if n % i == 0:
        print(i)





# Bài 050. Tính tổng tất cả ước số của n
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    if n % i == 0:
        S += i

print("Tổng ước số =", S)




# Bài 051. Tính tích tất cả ước số của n
n = int(input("Nhập n: "))

P = 1
for i in range(1, n+1):
    if n % i == 0:
        P *= i

print("Tích ước số =", P)




# Bài 052. Đếm số lượng ước số của n
n = int(input("Nhập n: "))

count = 0
for i in range(1, n+1):
    if n % i == 0:
        count += 1

print("Số lượng ước số =", count)





# 01.07 – ƯỚC SỐ LẺ / CHẴN
# Bài 053. Liệt kê tất cả ước số lẻ của n
n = int(input("Nhập n: "))

print("Ước số lẻ của n:")
for i in range(1, n+1):
    if n % i == 0 and i % 2 == 1:
        print(i)




# Bài 054. Tổng các ước số chẵn của n
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    if n % i == 0 and i % 2 == 0:
        S += i

print("Tổng ước số chẵn =", S)




# Bài 055. Tích các ước số lẻ của n
n = int(input("Nhập n: "))

P = 1
for i in range(1, n+1):
    if n % i == 0 and i % 2 == 1:
        P *= i

print("Tích ước số lẻ =", P)




# Bài 056. Đếm số lượng ước số chẵn của n
n = int(input("Nhập n: "))

count = 0
for i in range(1, n+1):
    if n % i == 0 and i % 2 == 0:
        count += 1

print("Số lượng ước số chẵn =", count)




# Bài 057. Tính tổng các ước số nhỏ hơn n của số nguyên dương n
n = int(input("Nhập n: "))

S = 0
for i in range(1, n):
    if n % i == 0:
        S += i

print("Tổng các ước số nhỏ hơn n =", S)




# 01.07 – CHỮ SỐ CỦA SỐ NGUYÊN
# Bài 058. Tính tổng các chữ số của n
n = int(input("Nhập n: "))

S = 0
while n > 0:
    S += n % 10
    n //= 10

print("Tổng các chữ số =", S)




# Bài 059. Đếm số lượng chữ số của n
n = int(input("Nhập n: "))

count = 0
while n > 0:
    count += 1
    n //= 10

print("Số lượng chữ số =", count)




# Bài 060. Tính tích các chữ số của n
n = int(input("Nhập n: "))

P = 1
while n > 0:
    P *= (n % 10)
    n //= 10

print("Tích các chữ số =", P)




# Bài 061. Đếm số lượng chữ số lẻ
n = int(input("Nhập n: "))

count = 0
while n > 0:
    digit = n % 10
    if digit % 2 == 1:
        count += 1
    n //= 10

print("Số lượng chữ số lẻ =", count)




# Bài 062. Tính tổng các chữ số chẵn của n
n = int(input("Nhập n: "))

S = 0
while n > 0:
    digit = n % 10
    if digit % 2 == 0:
        S += digit
    n //= 10

print("Tổng các chữ số chẵn =", S)




# Bài 063. Tính tích các chữ số lẻ của n
n = int(input("Nhập n: "))

P = 1
while n > 0:
    digit = n % 10
    if digit % 2 == 1:
        P *= digit
    n //= 10

print("Tích các chữ số lẻ =", P)




# Bài 064. Tìm chữ số lớn nhất của n
n = int(input("Nhập n: "))

max_digit = 0
while n > 0:
    digit = n % 10
    if digit > max_digit:
        max_digit = digit
    n //= 10

print("Chữ số lớn nhất =", max_digit)




# Bài 065. Tìm chữ số nhỏ nhất của n
n = int(input("Nhập n: "))

min_digit = 9
while n > 0:
    digit = n % 10
    if digit < min_digit:
        min_digit = digit
    n //= 10

print("Chữ số nhỏ nhất =", min_digit)




# Bài 066. Kiểm tra n có tồn tại chữ số chẵn hay không
n = int(input("Nhập n: "))

has_even = False
while n > 0:
    if (n % 10) % 2 == 0:
        has_even = True
        break
    n //= 10

if has_even:
    print("Có tồn tại chữ số chẵn")
else:
    print("Không có chữ số chẵn")




# Bài 067. Kiểm tra n có tồn tại chữ số lẻ hay không
n = int(input("Nhập n: "))

has_odd = False
while n > 0:
    if (n % 10) % 2 == 1:
        has_odd = True
        break
    n //= 10

if has_odd:
    print("Có tồn tại chữ số lẻ")
else:
    print("Không có chữ số lẻ")





# 01.08 – VÒNG LẶP NÂNG CAO
# Bài 068. Tính S(n) = 1! + 2! + 3! + … + n!
n = int(input("Nhập n: "))

def factorial(k):
    F = 1
    for i in range(1, k+1):
        F *= i
    return F

S = 0
for i in range(1, n+1):
    S += factorial(i)

print("S(n) =", S)





# Bài 069. Tính S(x, n) = x + x² + … + xⁿ
x = float(input("Nhập x: "))
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += x ** i

print("S(x,n) =", S)





# Bài 070. Tính S(x, n) = x² + x⁴ + … + x²ⁿ
x = float(input("Nhập x: "))
n = int(input("Nhập n: "))

S = 0
for i in range(1, n+1):
    S += x ** (2*i)

print("S(x,n) =", S)




# Bài 071. Tính S(x, n) = x + x³ + x⁵ + … + x^(2n+1)
x = float(input("Nhập x: "))
n = int(input("Nhập n: "))

S = 0
for i in range(0, n+1):
    S += x ** (2*i + 1)

print("S(x,n) =", S)




# # Bài 72: Tính S(n) = 1/1 + 1/(1+2) + 1/(1+2+3) + ... + 1/(1+2+...+n)
n = int(input("Nhap n: "))
s = 0
for i in range(1, n+1):
    s += 1 / (i*(i+1)/2)
print(f"Bai 72: {s:.6f}")




# # Bài 73: S = x + x^2/(1+2) + x^3/(1+2+3) + ... + x^n/(1+2+...+n)
x = int(input("Nhap x: "))
n = int(input("Nhap n: "))
s = 0
pow_x = x  # x^1
for i in range(1, n+1):
    s += pow_x / (i*(i+1)/2)
    pow_x *= x
print(f"Bai 73: {s:.6f}")




# Bài 74: S = x + x^2/2! + x^3/3! + ... + x^n/n!
from math import factorial
x = int(input("Nhap x: "))
n = int(input("Nhap n: "))
s = 0
pow_x = x
for i in range(1, n+1):
    s += pow_x / factorial(i)
    pow_x *= x
print(f"Bai 74: {s:.6f}")




## Bài 75: S = 1 + x^2/2! + x^4/4! + ... + x^(2n)/(2n)!
x = int(input("Nhap x: "))
n = int(input("Nhap n: "))
s = 1.0  # term đầu = 1
pow_x2 = x * x  # x^2
fact = 2    # 2! = 2
for i in range(1, n+1):
    s += pow_x2 / factorial(2*i)
    pow_x2 *= x * x
print(f"Bai 75: {s:.6f}")




# Bài 76: S = 1 + x + x^3/3! + x^5/5! + ... + x^(2n+1)/(2n+1)!
x = int(input("Nhap x: "))
n = int(input("Nhap n: "))
s = 1 + x
pow_x2 = x*x*x  # x^3
fact = 6         # 3! = 6
for i in range(1, n+n):
    s += pow_x2 / factorial(2*i + 1)
    pow_x2 *= x * x
print(f"Bai 76: {s:.6f}")




# Bài 77: S = 1^k + 2^k + ... + n^k
n = int(input("Nhap n: "))
k = int(input("Nhap k: "))
s = sum(i**k for i in range(1, n+1))
print(f"Bai 77: {s}")




# Bài 78: S = 1 + x + x^2 + ... + x^n
x = int(input("Nhap x: "))
n = int(input("Nhap n: "))
s = 0
t = 1
for i in range(n+1):
    s += t
    t *= x
print(f"Bai 78: {s:.6f}")




# Bài 79: S = 1.1! + 2.2! + 3.3! + ... + n.n!
from math import factorial
n = int(input("Nhap n: "))
s = sum(i * factorial(i) for i in range(1, n+1))
print(f"Bai 79: {s}")




# Bài 80: S = 1 + 2x + 3x^2 + ... + n x^{n-1} + (n+1)x^n   



# # Bài 81: S = 1/x + 2/x^2 + 3/x^3 + ... + n/x^n
x = int(input("Nhap x (≠0): "))
n = int(input("Nhap n: "))
s = 0
t = 1 / x
for i in range(1, n+1):
    s += i * t
    t /= x
print(f"Bai 81: {s:.6f}")




# Bài 82: S = sin(x) + sin(x^2) + ... + sin(x^n)
from math import sin
x = float(input("Nhap x (radian): "))
n = int(input("Nhap n: "))
s = 0
t = x
for i in range(1, n+1):
    s += sin(t)
    t *= x
print(f"Bai 82: {s:.6f}")




# Bài 83: S = sin x + sin x^2 + sin x^3 + ... + sin(x^n)
from math import sin
x = float(input("Nhap x: "))
n = int(input("Nhap n: "))
s = sum(sin(x**i) for i in range(1, n+1))
print(f"Bai 83: {s:.6f}")




# Bài 84: S = sin(x) + sin(sin(x)) + sin(sin(sin(x))) + ... (n lần sin lồng nhau)
from math import sin
x = float(input("Nhap x: "))
n = int(input("Nhap n: "))
s = 0
t = x
for i in range(n):
    t = sin(t)
    # lồng sin
    s += t
print(f"Bai 84: {s:.6f}")





# Bài 85: S = x - x² + x³ - x⁴ + ... + (-1)^{n+1} x^n
x = float(input("Nhap x: "))
n = int(input("Nhap n: "))
s = 0
t = x
sign = 1
for i in range(1, n+1):
    s += sign * t
    t *= x
    sign = -sign
print(f"Bai 85: {s:.10f}")





# Bài 86: S = -x² + x⁴ - x⁶ + ... + (-1)^n x^{2n}
x = float(input("Nhap x: "))
n = int(input("Nhap n: "))
s = 0
t = x*x
sign = -1
for i in range(1, n+1):
    s += sign * t
    t *= x*x
    sign = -sign
print(f"Bai 86: {s:.10f}")





# Bài 87: S = x - x^3 + x^5 - ... + (-1)^n x^{2n+1}
x = int(input("Nhap x: "))
n = int(input("Nhap n: "))
s = x
t = x**3
sign = -1
for i in range(1, n+1):
    s += sign * t
    t *= x*x
    sign = -sign
print(f"Bai 87: {s:.6f}")





# Bài 88: S = 1 - 1/(1+2) + 1/(1+2+3) - ... + (-1)^{n+1}/(1+...+n)
n = int(input("Nhap n: "))
s = 0
sign = 1
for i in range(1, n+1):
    s += sign / (i*(i+1)/2)
    sign = -sign
print(f"Bai 88: {s:.10f}")





# Bài 89: S = -x + x²/2 - x³/3 + ... + (-1)^n x^n / n
x = float(input("Nhap x: "))
n = int(input("Nhap n: "))
s = 0
t = x
sign = -1
for i in range(1, n+1):
    s += sign * t / i
    t *= x
    sign = -sign
print(f"Bai 89: {s:.10f}")






# Bài 90: S = -x + x²/2! - x³/3! + ... + (-1)^n x^n / n!
from math import factorial
x = float(input("Nhap x: "))
n = int(input("Nhap n: "))
s = 0
t = x
sign = -1
for i in range(1, n+1):
    s += sign * t / factorial(i)
    t *= x
    sign = -sign
print(f"Bai 90: {s:.10f}")




# Bài 91: S = -1 + x²/2! - x⁴/4! + ... + (-1)^{n+1} x^{2n}/(2n)!
from math import factorial
x = float(input("Nhap x: "))
n = int(input("Nhap n: "))
s = -1.0
t = x*x
sign = 1
for i in range(1, n+1):
    s += sign * t / factorial(2*i)
    t *= x*x
    sign = -sign
print(f"Bai 91: {s:.10f}")




# Bài 92: S = 1 - x + x³/3! - x⁵/5! + ... + (-1)^{n+1} x^{2n+1}/(2n+1)!
from math import factorial
x = float(input("Nhap x: "))
n = int(input("Nhap n: "))
s = 1 - x
t = x**3
sign = 1
for i in range(1, n+1):
    s += sign * t / factorial(2*i + 1)
    t *= x*x
    sign = -sign
print(f"Bai 92: {s:.10f}")




# Bài 93: S = √2 + √(2 + √2) + √(2 + √(2 + √2)) + ... (n lớp)
from math import sqrt
n = int(input("Nhap n: "))
s = 0
for i in range(n):
    s = sqrt(2 + s)
print(f"Bai 93: {s:.10f}")




# Bài 94: S = √n + √(n-1 + √(n-2 + ... + √1)) (n lớp)
from math import sqrt
n = int(input("Nhap n: "))
s = 0
for i in range(n, 0, -1):
    s = sqrt(i + s)
print(f"Bai 94: {s:.10f}")




# Bài 95: S(n) = √1 + √(2 + √(3 + ... + √n)) (n lớp căn, trong ra ngoài)
n = int(input("Nhap n (bai 95): "))
s = 0.0
for i in range(1, n+1):
    s = sqrt(i + s)
print(f"Bai 095: {s:.10f}")

# Bài 96: S(n) = √(n! + √((n-1)! + √((n-2)! + ... + √(1!)))) (n lớp căn)
n = int(input("Nhap n (bai 96): "))
s = 0.0
for i in range(n, 0, -1):
    s = sqrt(factorial(i) + s)
print(f"Bai 096: {s:.10f}")

# Bài 97: S(x,n) = √(x^n + √(x^{n-1} + √(x^{n-2} + ... + √x))) (n lớp căn)
x = float(input("Nhap x (bai 97): "))
n = int(input("Nhap n (bai 97): "))
s = 0.0
for i in range(n, 0, -1):
    s = sqrt(x**i + s)
print(f"Bai 097: {s:.10f}")

# Bài 98: S(n) = n + √(n-1 + √(n-2 + ... + √3 + √2))  → (n-1 lớp căn)
n = int(input("Nhap n (bai 98): "))
s = 0.0
for i in range(n-1, 1, -1):
    s = sqrt(i + s)
s = n + s
print(f"Bai 098: {s:.10f}")

# Bài 99: S(n) = n + √(n-1 + √(n-2 + ... + √2 + √1)) → n lớp căn
n = int(input("Nhap n (bai 99): "))
s = 0.0
for i in range(n, 0, -1):
    s = sqrt(i + s)
print(f"Bai 099: {s:.10f}")

# Bài 100: S(n) = n! + √((n-1)! + √((n-2)! + ... + √(2! + √(1!)))) → (n-1 lớp căn)
n = int(input("Nhap n (bai 100): "))
s = 0.0
for i in range(n-1, 0, -1):
    s = sqrt(factorial(i) + s)
s = factorial(n) + s
print(f"Bai 100: {s:.10f}")

# Bài 101. Tính S(n) = 1 + 1/2 + 1/3 + … + 1/n với độ chính xác 10^{-6}.
s = 0.0
i = 1
while True:
    s += 1/i
    if 1/(i*(i+1)) < 1e-6:      # phần dư < 10^{-6}
        break
    i += 1
print(f"Bài 101: {s:.10f}")

# Bài 102. Tính S(n) = 1/2 + 1/4 + … + 1/(2n-1) + 1/(2n) với độ chính xác 10^{-6}.
s = 0.0
term = 0.5
while term >= 1e-6:
    s += term
    term /= 2
print(f"Bài 102: {s:.10f}")

# Bài 103. Tính S(n) = 1 + 1/3 + 1/5 + … + 1/(2n-1) + 1/(2n+1) với độ chính xác 10^{-6}.
s = 0.0
i = 1
while True:
    term = 1/(2*i - 1)
    if term < 1e-6: break
    s += term
    i += 1
print(f"Bài 103: {s:.10f}")


# BÀI 104
# Tính S(n) = 1/2 + 1/(2×3) + 1/(3×4) + … + 1/(n×(n+1)) 
# với độ chính xác 10^{-6}
s = 0.0
i = 2
while True:
    term = 1 / (i * (i + 1))        # term hiện tại
    if term < 1e-6:                 # khi term nhỏ hơn 10^{-6} thì dừng
        break
    s += term
    i += 1
print(f"Bài 104: {s:.12f}")


# BÀI 105
# Tính S(n) = 1 + 1/2 + 1/(1+2+3) + 1/(1+2+3+4) + … + 1/(1+2+…+n)
# với độ chính xác 10^{-6}

s = 0.0
i = 1
while True:
    tong_mau = i * (i + 1) // 2     # tổng 1+2+...+i = i(i+1)/2
    term = 1.0 / tong_mau
    if term < 1e-6:
        break
    s += term
    i += 1
print(f"Bài 105: {s:.12f}")


# Bài 106. Tính sin(x) với độ chính xác 10^{-6} theo công thức Taylor
x = float(input("Nhập x (radian) cho sin: "))
s = x
term = x
i = 1
while abs(term) >= 1e-6:
    term = -term * x*x / ((2*i)*(2*i+1))
    s += term
    i += 1
print(f"Bài 106 - sin({x}) ≈ {s:.10f}")

# Bài 107. Tính cos(x) với độ chính xác 10^{-6}
x = float(input("Nhập x (radian) cho cos: "))
s = 1.0
term = 1.0
i = 1
while abs(term) >= 1e-6:
    term = -term * x*x / ((2*i-1)*(2*i))
    s += term
    i += 1
print(f"Bài 107 - cos({x}) ≈ {s:.10f}")

# Bài 108. Tính e^x với độ chính xác 10^{-6}
x = float(input("Nhập x cho e^x: "))
s = 1.0
term = 1.0
i = 1
while abs(term) >= 1e-6:
    term *= x / i
    s += term
    i += 1
print(f"Bài 108 - e^{x} ≈ {s:.10f}")

# Bài 109. Tính hằng số e với độ chính xác 10^{-6}
s = 1.0
term = 1.0
i = 1
while term >= 1e-6:
    i += 1
    term /= i
    s += term
print(f"Bài 109 - e ≈ {s:.10f}")

# Bài 110. Tính π theo chuỗi Leibniz với độ chính xác 10^{-6}
pi = 0.0
sign = 1
i = 1
while True:
    term = sign / i
    if abs(term) < 1e-6: break
    pi += term
    sign = -sign
    i += 2
pi *= 4
print(f"Bài 110 (Leibniz): π ≈ {pi:.10f}")

# Bài 111. Tính π theo Nilakantha
pi = 3.0
sign = 1
i = 2
while True:
    term = 4 / (i*(i+1)*(i+2))
    if term < 1e-6: break
    pi += sign * term
    sign = -sign
    i += 2
print(f"Bài 111 (Nilakantha): π ≈ {pi:.10f}")



