## 第二章 (✅⚠️🧠)
- 第一題✅
```python
n = int(input())
if n % 2 == 0:
    print(f'{n} is an even number.')
else:
    print(f'{n} is not an even number.')
```
- 第二題✅
```python
n = int(input())
if (n%3==0) and (n%5==0):
    print(f'{n} is multiple of 3 and 5.')
elif n%3==0 :
    print(f'{n} is multiple of 3.')
elif n%5==0 :
    print(f'{n} is multiple of 5.')
else:
    print(f'{n} is not multiple of 3 and 5.')
```
- 第三題✅
```python
n = int(input())
if n %100==0 or(n%4==0 and n%100!=0):
    print(f'{n} is a leap year')
else :
    print(f'{n} is not a leap year')
```
- 第四題✅
```python
a, b = [int(input()) for _ in range(2)]
ops = input()

match ops:
    case '+': print(a + b)
    case '-': print(a - b)
    case '*': print(a * b)
    case '/': print(a / b)
    case '//': print(a // b)
    case '%': print(a % b)
    case _: print("不支援的運算符號")
```
- 第五題✅
```python
ch = input()
if ch.isdigit():
    print(f'{ch} is a number.')
elif ch.isalpha():
    print(f'{ch} is a alphabet.')
else:
    print(f'{ch} is a symbol.')
```
- 第八題✅
```python
num = int(input("Enter a number: "))
print(f'{num:X}') # 大寫,  10->16
hex_str = (input('Enter a hex string: '))
n = int(hex_str,16) # 16->10 ,16可以改成想顯示的進制
print(n)
```
- 第十一題✅
```python
import random
num = random.randint(1,100)
if num %2 ==0:
    print(f'{num} is even number.')
else:
    print(f'{num} is odd number.')
```
- 第十四題✅
```python
s = input()
print(f'{s} is a palindrome number.'if s == s[::-1] else'is not a palindrome number.')# s == s[::-1]用來反轉數字
```
> s[::-1]用來反轉字串
- 第十五題✅
```python
num = [int(input('Enter integer: ')) for _ in range(3)]

print("The sorted number is", *sorted(num))
print("The reverse sorted number is", *sorted(num, reverse=True)) 
```
**星號**是用來去掉[  ]的