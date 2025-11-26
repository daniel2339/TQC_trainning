第八章 (✅⚠️🧠)
===

第一題
---
- 使用`enumerate`
- 用來在迴圈中**同時拿到index及value**
- 語法:`enumerate(可迭代物件,start=0)`
- 可迭代物件:像是`list`,`tuple`,`str`等等
- `start=0`:索引從第幾個開始，預設值為0
```python
a = input()

for i,v in enumerate(a):
    print(f'Index of {v} is {i}')
```

第二題
---
- ASCII code可以透過`ord(n)`來尋找
```python
a = input()
ans=0

for i,v in enumerate(a):
    print(f'ASCII code for {v} is {ord(v)}')
    ans+=ord(v)
print(ans)
```

第三題
---
- 不用用到`map`,因為`input().split()`本來就會取得list
```python
s = input().split()
print(*s[-3:])
```

第五題
---
- 置中用[**^**]
```python
s=input()
print(f'|{s:<10}|\n|{s:^10}|\n|{s:>10}|')
```

第六題
---
- 用`count`來計算出現次數
```python
def compute(s,a):
    return s.count(a)

s= input()
word = input()
print(compute(s,word))
```

第七題
---
```python
num = list(map(int, input().split()))
print(f'Total = {sum(num)}\nAverage = {sum(num)/len(num)}')
```

第八題
---
```python
def is_ssn(s):
    if len(s) != 11:
        return False
    if s[3]!= '-' or s[6] != '-':
        return False
    part1 = s[:3]
    part2 = s[4:6]
    part3 = s[7:]

    return part1.isdigit() and part2.isdigit() and part3.isdigit()


if is_ssn(input()):
    print('Valid SSN')
else:
    print('Invalid SSN')
```