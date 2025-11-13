def nq(n,f):
    s={f};p={f};m={-f}
    b=[["."]*n for _ in range(n)]
    b[0][f]="Q";r=[]
    def bt(i):
        if i==n: r.append(["".join(x) for x in b]);return
        for c in range(n):
            if c in s or i+c in p or i-c in m: continue
            s.add(c);p.add(i+c);m.add(i-c);b[i][c]="Q"
            bt(i+1)
            s.remove(c);p.remove(i+c);m.remove(i-c);b[i][c]="."
    bt(1);return r

n=8;f=1
for x in nq(n,f)[0]: print(*x)
