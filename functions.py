def minmax(data):
    return min(data) , max(data)

print(minmax([1,3,5,7,9,]))

def factorial(n):
    f = 1
    for i in range(1,n+1):
        f= f*i
    return f

num = int(input('Please Enter a Number: '))


def recursive(n):
    if n==0 or n==1:
        return 1
    else:
        return n*recursive(n-1)

recursive_result = recursive(num)

res = factorial(num)
print("Factorial of ",num,"is",res)
print("Factorial using recursive", recursive_result)


