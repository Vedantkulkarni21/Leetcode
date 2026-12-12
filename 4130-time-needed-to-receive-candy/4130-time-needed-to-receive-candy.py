class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        time = 0
        numChildren += 1
        while numAdults > 0 or numChildren >0:
            rem = 0
            if numAdults >= 0:
                numAdults = numAdults - 4
                if numAdults < 0:
                    rem = abs(numAdults)
                    numAdults = 0 
            if numChildren > 0:
                numChildren = numChildren - 8
                if rem != 0:
                    numChildren-=rem
                if numChildren == 0 or numChildren < 0:
                    return time

            time+=5

        return time
                
            