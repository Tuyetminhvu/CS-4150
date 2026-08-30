def makingSoup(n,x,y):
    if n == 1:
        return x*y
    else:
        m = n//2
        shifting = 10**m
        a = x//shifting
        b = x % shifting
        c = y//shifting
        d = y % shifting

        e = makingSoup(m,a,c)
        f = makingSoup(m,b,d)
        g = makingSoup(m,b,c)
        h = makingSoup(m,a,d)

    return 10**(2*m) * e + (h + g) * shifting + f 

n = int(input().strip())
x = int(input().strip())
y = int(input().strip())

print(makingSoup(n, x, y))