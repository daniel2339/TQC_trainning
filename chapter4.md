第四章 (✅⚠️🧠)
===
第二題✅
---
```python
ans =[]
while True:
    n = int(input())
    if n == 9999:
        break
    ans.append(n)
print(min(ans))
```

第三題✅
---
```python
a = int(input())
b = int(input())
ans=[]
# print(*list(i for i in range(a,b+1) if i %4 ==0 or i%9==0)) #這樣沒辦法排版 但答案正確
count =0
for i in range(a,b+1):
    if i%4==0 or i%9==0:
        print(f'{i:<4}',end='')
        ans.append(i)
        count+=1
        if count%10 ==0:
            print()
if count % 10 != 0:
    print()
print(len(ans))
print(sum(ans))
```

第五題✅
---
```python
while True:
    n = int(input())
    if n == -9999:
        break

    match n:
        case n if 90 <= n <= 100:
            print("A")
        case n if 80 <= n < 90:
            print("B")
        case n if 70 <= n < 80:
            print("C")
        case n if 60 <= n < 70:
            print("D")
        case n if n < 60:
            print("E")
```

第十題⚠️
---
```python
n=int(input())

for i in range(1,n+1):
    print(' '*(n-i) + '*'*(2*i-1) )
```
> 這樣在**同一行**同時印空白與星號，而不是分開印。

第十三題✅
---
```python
import math

a= int(input())
b= int(input())
c= int(input())
print(f'gcd({a},{b},{c})={math.gcd(a, b, c)}')
```

第十四題⚠️
---
```python
import math
def prime_num(num):
    if num <=1:
        return False
    for i in range(2,int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True


n =int(input())
if prime_num(n):
    print(f'{n} is prime number.')
else:
    print(f'{n} is prime number.')
```

第十五題⚠️
---
```python
import math

def is_prime(num):
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True


n = int(input("Enter how many prime numbers you want: "))

count = 0        # 已找到的質數數量
num = 2          # 從 2 開始檢查
primes = []      # 存放質數的清單

while count < n:
    if is_prime(num):
        primes.append(num)
        count += 1
    num += 1

print(primes)
```