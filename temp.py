# t = 0.04*31.5 + 0.03*80 + 0.2*88 + max((0.45*24)+(0.15*49),(0.4*24)+(0.1*49)+(0.2*45))
# print(t)

def avg(l):
    res = 0
    for i in l:
        res += i
    return res/len(l)


l = [0.98, 4.75, 0.39, 2.04]
print(avg(l))