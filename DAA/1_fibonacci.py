def fib_iter(n):
    if n<2: return n,1
    a,b,steps=0,1,1
    for _ in range(2,n+1):
        a,b=b,a+b
        steps+=1
    return b,steps

def fib_recur(n,m=None,s=0):
    if m is None: m={0:0,1:1}
    if n in m: return m[n],s+1
    v1,s=fib_recur(n-1,m,s)
    v2,s=fib_recur(n-2,m,s)
    m[n]=v1+v2
    return m[n],s+1

n=int(input("Enter a Number :"))
i_val,i_steps=fib_iter(n)
r_val,r_steps=fib_recur(n)

print("Iterative:",i_val,"Steps:",i_steps)
print("Recursive:",r_val,"Steps:",r_steps)
