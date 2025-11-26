第九章 (✅⚠️🧠)
===

第一題
---
- `"w"`用來寫入檔案
- 如果檔案內原本有資料在裡面，則會被新資料覆蓋

```python
with open('write.txt', 'w') as testfile:
    for _ in range(5):
        data = input()
        testfile.write(data +'\n')
```

第二題
---
- `'r'`用來讀取資料
- 讀取出來的資料為`str`
- 所以要將他轉成`int`才可以進行運算
```python
with open('read.txt','r') as f:
    data = f.read().split()
    num = list(map(int, data))
    print(sum(num))
```

第三題
---
- `f.seek(offset, whence)`
  - `offset`：從 whence 開始要移動多少
  - `whence`：
    - 0 → 從檔案開頭

        1 → 從目前位置

        2 → 從檔案結尾
  - 因為用`a+`所以會指向最後一行(空的地方)
  - 所以需要用seek來指回第一行來進行read及print
```python
with open ('data.txt','a+') as f:
    for _ in range(5):
        f.write('\n'+input())
    print('Append completed!')
    print('Content of "data.txt":')

    f.seek(0,0)
    print(f.read())
```

第四題🧠
---
- 透過`for line in f`來自動逐行讀取
```python
people=[]

with open('read.txt','r') as f:
    for line in f:
        name,heigh,weight=line.split()
        people.append([name,int(heigh),int(weight)])

tallest =max(people,key=lambda x:x[1])
heaviest = max(people,key=lambda x:x[2])

print(f"Tallest: {tallest[0]} ({tallest[1]} cm)")
print(f"Heaviest: {heaviest[0]} ({heaviest[2]} kg)")
```

第五題
---
- `r+`:可讀可寫
- 從頭開始覆蓋(`a+`是從尾開始改)
- 如果要刪除特定字可用`replace`來處理
- `data.replace(要被改的字,要改成什麼字)`

```python
f_name = input()
s=input()

with open(f_name,'r+') as f:
    data=f.read()
    print('=== Before the deletion')
    print(data)

    data =data.replace(s,'')
    print('=== After deletion')
    print(data)
```

第六題
---
```python
f_name = input()
a=input()
b=input()

with open(f_name,'r+') as f:
    data=f.read()
    print('=== Before the deletion')
    print(data)

    data =data.replace(a,b)
    print('=== After deletion')
    print(data)
```

第七題
---
```python
file_name = input("輸入檔名： ")

with open(file_name, "r") as f:
    lines = f.readlines()   # 一次讀取每一行（含 \n）

# 行數
line_count = len(lines)

# 單字數（用 split 來切割）
word_count = 0
for line in lines:
    word_count += len(line.split())

# 字元數（不含空白）
char_count = 0
for line in lines:
    for ch in line:
        if not ch.isspace():    # isspace() 會判斷 空白 / tab / \n
            char_count += 1

print(f"Line count: {line_count}")
print(f"Word count: {word_count}")
print(f"Char count (no spaces): {char_count}")

```