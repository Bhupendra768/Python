## Star Pattern
x = int(input('Enter a no. - '))

## Triangle pattern
for i in range(1, x):
    print(" " *(x - i),end = "")
    print("*" * (2 * i - 1))


## rectangle pattern
if x % 2 == 0:
    a = int(x/2)
else:
    a = int((x + 1)/2)
    
for i in range(1, a + 1):
    if i == 1 or i == a :
        print("*" * (2*x-1))
    else:
        print("*", end = "")
        print(" " *(2*x - 3), end = "")
        print("*")
    
