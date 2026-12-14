import bisect, glob
rows, = glob.glob('/input/*')
line = open(rows.replace('in','out'),'w')
n = map(int, open(rows).read().split())
for start in range(next(n)):
    rows = []
    for start in range(next(n)):
        start = bisect.bisect(rows, y:= next(n) - 2)
        rows[start:start + 1] = y + 1,
    print(len(rows), file = line)