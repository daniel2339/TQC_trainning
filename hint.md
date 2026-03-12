# Python
## List comprehension（列表生成式）
---

- **範例：**
```python
num = [int(input('Enter integer: ')) for _ in range(3)]
```
- 流程說明:
  1. for _ in range(3) 要執行三次
  2. 每次要求使用者輸入一個數字 --> input()
  3. 轉成整數 -->int()
  4. 放進list -->[...]
  5. 這樣就會產生一個**完整的list**

## Generator expression(生成器表達式)
- **範例:**
```python
num = (int(input('Enter integer: ')) for _ in range(3))
```
- 流程說明:
for _ in range(3):  
    等到**需要用到時**（例如 sum 或 list()）  
    才真正執行 → 產生一個值 → 交出去 → 再產生下一個
- 記憶體運作:  
8 → yield 出去（交給 sum 或 print）  
6 → yield 出去  
1 → yield 出去  
⚠️ 不會把 [8,6,1] 全部存起來，  
只能「跑一次」就沒了（你不能重複取用，因為資料是即時產生的）

- **判斷使用時機:**  
    如果你「只用一次」 → 用 generator  
如果你「要重複用、要存資料」 → 用 list

### 例題:
```python
# 第一題
sqr=[i*i for i in range(1,11)]
print(sqr)

# 第二題
print(list(i for i in range(21) if i % 2==0))
# 如果沒有打list的話她會印出<generator object <genexpr> at ...>
# 因為我只有建立，沒有把它輸出

odd =[i for i in range(21) if i % 2==0]
print(odd)

# 第三題
words = ['hi', 'python', 'sun', 'developer', 'dog']
result = [w for w in words if len(w) >3]
print(result)

# 練習五
print(sum(i for i in range(1,101)))

# 練習七
num =[int(input()) for _ in range(5)]
print(*list(i*i for i in num if i %2 !=0),end=' ')
```

## lambda
- **匿名函式**
- 不用寫`def`、不用寫名字、臨時用
- 例如:
  - `lambda x:x+1`等於`def add(x):return x+1`
- 只能有一行運算式 
- 使用時機:
  1. 當一個函式只要用一次
  2. 排序、找最大最小時指定「依據」
  3. 在 map / filter / reduce 裡使用（很常見）
  4. GUI、callback 常用（事件處理）
  5. 字典 dispatch（把行為封裝進 dict）

## map
- 把某函式套用到一個iterable(可跌代對象)的每個元素
- 語法:
```python
map(function, iterable)
```
### 例題1
- 要將一個list裡的str轉成int
- 在result要用list是因為map回傳的是**map object**
- 所以要把她轉成一個list
- 結果就會得到[1,2,3]
``` python
nums = ["1", "2", "3"]
result = list(map(int , nums))
```
### 例題2
- 輸入數字，輸出所有數字平方的總和
- 兩種寫法
```python
print(sum(n*n for n in map(int, input().split())))
```
```python
num = list(map(int, input().split()))
print(sum(n*n for n in num))
```

## enumerate
- 會幫助在迴圈中同時拿到**index**及**element**
- 他會回傳一個tuple
- 語法
```python
enumerate(iteralbe)
```
- 預設的index從0開始，也可以改成從一開始
```python
nums = [10, 20, 30]
for i, n in enumerate(nums, 1):
    print(i, n)
```
- 會輸出  
1 10  
2 20  
3 30  
### 例題
- TQC的403倍數計算總合
- 運用list comprehension和enumerate
```python
a = int(input())
b = int(input())

num = [i for i in range(a, b + 1) if i % 4 == 0 or i % 9 == 0]

for i ,nums in enumerate(num,1):
    print(f"{nums:<4}",end=" ")
    if i %10 ==0:
        print()

print(f"\n{len(num)}\n{sum(num)}")
```

## mach case
- 就是switch case 的pyhton寫法

## 連加計算
- 可以直接用range&rarr;他是interable
```python
def compute(a,b):
    return sum(range(a,b+1))

print(compute(int(input()),int(input())))
```

## 判斷質數
- 只要有一個數字可以整除被檢查數字就不是質數
- 所以只要有中一個就回傳`False`
```python
def compute(a):
    for i in range(2,int(a**0.5+1)):
        if a%i==0:
            return False
    return True

n = int(input())
ans=[]
for i in range(2,n+1):
    if compute(i):
        ans.append(i)

print(*ans)
print(len(ans))
print(sum(ans))
```
- 找質數的另一種寫法:**Sieve of Eratosthenes**
```python
n = int(input())

prime = [True] * (n + 1)
prime[0] = prime[1] = False

for i in range(2, int(n**0.5)+1):
    if prime[i]:
        for j in range(i*i, n+1, i):
            prime[j] = False

for i in range(1,n+1):
    if prime[i]:
        print(i, end=" ")
```
- 主要就是把找到的質數的倍數先去除 剩下的就都是質數了

## 費氏數列
```python
def compute(n):
    a , b =0,1
    for i in range(n):
        print(a,end=" ")
        a,b = b,a+b

compute(int(input()))
```