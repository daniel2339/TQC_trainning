# TQC練習   (✅⚠️🧠)
## 第一章
- 第一題✅
```python
num1=int(input())
num2=int(input())
num3=int(input())
num4=int(input())

print(f'|{num1:>5}{num2:>5}|\n|{num3:>5}{num4:>5}|')
print(f'|{num1:<5}{num2:<5}|\n|{num3:<5}{num4:<5}|')
```
- 第二題✅
```python
num1=float(input())
num2=float(input())
num3=float(input())
num4=float(input())

print(f'|{num1:>7.2f}{num2:>7.2f}|\n|{num3:>7.2f}{num4:>7.2f}|')
print(f'|{num1:<7.2f}{num2:<7.2f}|\n|{num3:<7.2f}{num4:<7.2f}|')
```
- 第三題✅
```python
num1, num2, num3, num4 = [input() for _ in range(4)]

print(f'|{num1:>10}{num2:>10}|\n|{num3:>10}{num4:>10}|')
print(f'|{num1:<10}{num2:<10}|\n|{num3:<10}{num4:<10}|')

```
- 第四題✅
```python
import math
pi = math.pi

num = int(input())
print(f'Radius = {num:.2f}\nPerimeter = {2*pi*num:.2f}\nArea = {num**2:.2f}')
```
- 第九題✅
```python
import math
num = int(input())

print(f'Area = {(5*pow(num,2))/(4*math.tan(math.pi/5)):.4f}')
```
- 第十題✅
```import math
n,s=(int(input()) for _ in range(2))

print(f'Area = {(n*pow(s,2))/(4*math.tan(math.pi/n)):.4f}')```
- 