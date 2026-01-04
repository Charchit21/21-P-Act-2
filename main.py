def sum(n):
    return n*(n+1)//2

# The Time complexity for the above function is 1 becoz for different values of input the output will always be a single result.

def arraysum(a):
    sum = 0
    for i in a:
        sum = sum +1
    return sum

a=[1,2,3,4,5,6]
arraysum(a)

# FOr the above Program the time complexity is n because the input given is directly proportional to the time the loop will called and thus the time taken

def summ(n):
    if(n<=0):
        return
    return n + summ(n-1)

# The time complexity for the above program is n because the function is only executing n no of thime for different input values.