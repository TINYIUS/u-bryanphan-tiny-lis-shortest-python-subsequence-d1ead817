import bisect, glob
a, = glob.glob('/input/*')
line = open(a.replace('in', 'out'), 'w')
n = map(int, open(a).read().split())
for i in range(next(n)):
    a = []
    for i in range(next(n)): i = bisect.bisect_left(a, b := next(n)); a[i: i + 1] = b,
    print(len(a), file = line)