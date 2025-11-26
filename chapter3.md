第三章 (✅⚠️🧠)
===
第一題✅
---
```python
a=int(input())
b=int(input())
print(sum(range(a,b+1)))
```
> sum直接把所有值加總

第二題⚠️
---
```python
a=int(input())
b=int(input())
print(sum(i for i in range(a,b+1) if i % 2==0))#Generator expression
```

第三題⚠️
---
```python
n = int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(f'{i*j:>4}',end='')
    print()
```
> 利用朝狀迴圈來控制外層及內層

第四題✅
---
```python
n =int(input())
print(sum(i for i in range(1,n+1)if i % 5==0))
```

第五題✅
---
```python
n = input()
print(n[::-1])
```
> 是反轉字串 所以讀取進來要是**字串**不用轉成int

第六題✅
---
```python
n = int(input())
ans=1

for i in range(1,n+1):
    ans*=i
print(ans)
```
```python
import math
n = int(input())
print(math.factorial(n))
```
>有兩種寫法，第二種是直接用內建math的模組

第七題✅
---
```python
n = int(input())

for i in range(1,n+1):
    for j in range(1,n+1):
        print(f'{j}*{i}={i*j:<4}',end=' ')
    print()
```

第八題✅
---
```python
n = int(input())

while n:
    num = input()
    ans = sum(int(dig) for dig in num)
    print(f"Sum of all digits of {num} is {ans}")
    n -=1
```