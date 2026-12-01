import math
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        low=1
        high=2000000000
        ab=math.lcm(a,b)
        bc=math.lcm(b,c)
        ca=math.lcm(c,a)

        abc=math.lcm(ab,c)

        while low<high:
            mid=(low+high)//2

            count=(mid//a + mid//b + mid//c - mid//ab - mid//bc - mid//ca + mid//abc)

            if count>=n:
                high = mid
            else:
                low = mid+1
        return low