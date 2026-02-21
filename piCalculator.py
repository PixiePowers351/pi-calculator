import math
from decimal import Decimal
piA = 3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679
accH = 0
mA = [0, 0]
for x in range (0,307):
    for y in range (1,9):
        n = float(Decimal(y*10**x))
        pi = float(math.sin(math.radians(360/n)))*n/2
        acc = 0
        for x in range(0,len(str(pi))-1):
            if str(pi)[x:x+1]==str(piA)[x:x+1]:
                acc = acc + 1
            else:
                break
        if accH < acc:
            accH = acc
            mA[0] = y
            mA[1] = x
n = float(Decimal(mA[0]*10**mA[1]))
pi = float(math.sin(math.radians(360/n)))*n/2
print(format(pi, '.100f'))
print('Accurate upto',accH,'digits')
input()