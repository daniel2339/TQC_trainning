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
