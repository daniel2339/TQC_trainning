# TQC重點

## 金字塔
1. 先觀察有幾行&rarr;放在外層 for
2. 每行印幾個&rarr;放在內層 for
3. 每個位置印什麼&rarr;print()
### 例題
#### 正金字塔
```python
a = int(input())

for i in range(1,a+1):
    print(' ' * (a-i) + '*' * (2*i -1))
```
- 一共會有a行
- 每一行只會印出一個東西，就是**空白加上星號**，所以不需要兩層迴圈
#### 倒金字塔
```python
a = int(input())

for i in range(a,0,-1):
    print(' ' * (a-i) + '*' * (2*i -1))
```
- 只需要把for迴圈改成從大到小即可
#### 菱形
```python
a = int(input())

for i in range(1,a+1):
    print(' '* (a-i)+"*" * (2*i-1))

for i in range(a-1,0,-1):
    print(' '* (a-i)+"*" * (2*i-1))
```
- 把它分成上下兩個金字塔即可

## 反轉字串
- 用[::-1]
### 例
```python
a = input()
print(a[::-1])
```

## 階層
- 用**math.factorial**
### 例
```python
import math
a = input()

print(math.factorial(int(a)))
```

## 乘法表
- 透過兩層迴圈來控制
```python
a = int(input())

for i in range(1,a+1):
    for j in range(1,a+1):
        print(f"{j} * {i} = {j*i}",end=" ")
    print()
```

