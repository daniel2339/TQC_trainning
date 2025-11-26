第五章 (✅⚠️🧠)
===
第四題✅
---
運用到math的pow函式(pow(a,b))就是等於a的b次方
```python
import math

def compute(a,b):
    return pow(a,b)


x=int(input())
y=int(input())
print(compute(x,y))
```

第五題✅
---
```python
def compute(ch,a,b):
    for i in range(0,b):
        for j in range(0,a):
            print(f'{ch} ',end='')
        print()

char= input()
x=int(input())
y=int(input())
compute(char,x,y)
```

第七題✅
---
1. range裡面**只能放int**不能是float
2. **return True**要放在會圈外面 才可以讓所有可能的數字跑完
```python
import math

def compute(num):
    if num <=1:
        return False
    for i in range(2,int(math.sqrt(num))+1):
        if num % i == 0:
            return False
    return True



a=int(input())
prime=compute(a)
if prime:
    print("Prime")
else:
    print("Not Prime")
```

第八題✅
---
- **map**用法:**map(函式, 要處理的資料)**
- map() 會「把某個函式」套用在一整排東西上，幫你省掉 for 迴圈
- 如果要印出map後的資料,要和generator一樣用**list**
- `a, b = map(int, input().split(','))`這代表:
    1. 使用者輸入12,8
    2. 透過`split(',')`隔開逗號
    3. 變成`map(int,['12','8'])`(這裡的12和8還不是int)
    4. 透過`map`把int函式分別給12和8 
    5. 最後再分配給a和b 
       - 總結:map(int, input().split(','))
            就是把使用者輸入的字串分割後，逐一轉成整數，
            最後解包給 a 和 b。
```python
import math

def compute(a,b):
    print(math.gcd(a,b))

a, b = map(int, input().split(','))  # 用逗號切開
compute(a,b)
```

第十題⚠️
---
- **費氏數列**
```python
def compute(n):
    a, b = 0, 1           # 起始兩項
    seq = []              # 用來儲存每一項
    for _ in range(n):    # 重複 n 次
        seq.append(a)     # 把當前的 a 加入清單
        a, b = b, a + b   # 更新：a 變 b, b 變 a+b
    return seq

n = int(input("請輸入要產生的項數: "))
print(*compute(n))        # *解包清單輸出
```
- `a,b`:起始為 0、1，每輪更新為新的兩項
- `seq[]`:用來儲存所有費氏數列的項目
- `a,b=b,a+b`:**核心更新式**下一個 a 變成原本的 b，下一個 b 變成原本的 a+b
- 最後**print**用*是因為可以直接輸出沒有[]的樣式

第十一題✅
---
- 亂數(random)
```python
import random

def randNUM(n):
    print(f"隨機產生 {n} 個數字：")
    for i in range(1, n + 1):
        print(random.randint(1, 100), end=' ')
        if i % 10 == 0:
            print()
    if n % 10 != 0:
        print()  # 結尾補換行

def main():
    a = int(input("請輸入要產生的數量: "))
    randNUM(a)

main()

```

第十四題✅
---
- **階層**
- 可以使用`math`中的`factorial()`函數求得
```python
import math

def factor(n):
    for i in range(1,n+1):
        print(f'{i}! = {math.factorial(i)}')
def main():
    n = int(input())
    factor(n)
main()
```
