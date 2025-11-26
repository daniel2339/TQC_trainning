第六章 (✅⚠️🧠)
===

第一題
---
```python
num = [int(input()) for _ in range(12)]

# 印出排版
for i in range(12):
    print(f"{num[i]:>3}", end=" ")
    if (i + 1) % 3 == 0:
        print()

# 直接切出偶數 index → [::2]
ans = sum(num[::2])

print(ans)
```

第三題
---
- `sorted()`不會修改原本的list
- `reverse=True`直接排大到小
- `[:3]`取出前三個

```python
num = [int(input()) for _ in range(10)]
top3 = sorted(num, reverse=True)[:3]
print(*top3)
```

第四題
---
- 透過`statistics`import`multimode`→用來尋找**多個**眾數
- `count = num.count(modes[0])`→計算眾數的出現次數

```python
from statistics import multimode

num = [int(input()) for _ in range(10)]
# num = list(map(int, input().split())) 如果使用者輸入的是一排的數字(例如:4 6 15 14)就要用小括號

modes=multimode(num)
count = num.count(modes[0])
print(*modes)
print(count)
```

第五題
---
```python
num =list(int(input()) for _ in range(10))

num.remove(max(num))
num.remove(min(num))

print(sum(num))
print(f'{(sum(num))/8:.2f}')
```

第六題
---
- 要記得加`end`來取消換行

```python
def compute(row,col):
    for r in range(row):
        for c in range(col):
            print(f'{c-r:>4}',end='')
        print()

rows =int(input())
cols =int(input())
compute(rows,cols)
```

第八題
---
```python
num =[int(input()) for _ in range(9)]

num_max = max(num)
num_min = min(num)

position_max = num.index(num_max)
position_min = num.index(num_min)

print(f'Index of the largest number is {num_max} is :({position_max//3},{position_max%3})')
print(f'Index of the smallest number is {num_min} is :({position_min//3},{position_min%3})')
```

第十二題
---
- 練習`sorted`用法 
- `[:3]`取前三個
```python
def compute(lst):
    s = sorted(lst,reverse=True)[:3]
    return s

num=[int(input()) for _ in range(10)]
ans =compute(num)
print(num)
print(ans)
```

第十三題
---
- 練習random
- `random.sample(range,k)`可產生不重複的k個數字
- **list comprehension**不能放在`sorted`後面
- 應該要先產生list再去sorted
```python
import random

def lotto():
    num = sorted(random.sample(range(1,50), 5))
    print(num)

def main():
    for _ in range(5):
        lotto()

main()
```