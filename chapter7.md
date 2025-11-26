第七章 (✅⚠️🧠)
===

第一題
---
- **Tuple**
- 要加入數字要用`tuple1+=(num,)，**一定要加逗號**
- 不能改變元素值
- **無法刪除**個別元素和取代數組中的資料
```python
tuple1 =()
while True:
    num=int(input())
    if num==-9999:
        break
    tuple1+=(num,)
print(tuple1)
print(len(tuple1))
print(max(tuple1))
print(min(tuple1))
print(sum(tuple1))
```
第四題
---
- **集合**
- **不包含重複**的資料

```python
num = set()

while True:
    n = int(input())
    if n == -9999:
        break
    num.add(n)

print(len(num))
print(max(num))
print(min(num))
print(sum(num))
```
第五題
---
- `set`要包在外面
```python
set1 =set(int(input()) for _ in range(5))
set2 = set(int(input()) for _ in range(3))
set3 = set(int(input()) for _ in range(9))
print(set2.issubset(set1))
print(set3.issuperset(set1))
```

第六題
---
- 因為`set`不能放重複的東西，所以透過`set`的長度就可以知道有沒有26個字母都有

```python
def is_pangram(s):
    s = s.lower()
    letters = set(c for c in s if c.isalpha())
    return len(letters) == 26

n = int(input())
while n:
    sentence = input()
    print(is_pangram(sentence))
    n -= 1
```