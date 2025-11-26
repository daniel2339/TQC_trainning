# Python
===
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

