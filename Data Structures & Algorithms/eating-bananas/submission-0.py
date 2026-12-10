import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # piles of bannanas of piles[i] amount
        # h: amount of hours to eat bannanas
        # pick bannanas ate per hour
        # if a pile has less than k bannas you spend whole hour eating pile
        # figure out minimum int k to eat all bannanas in h hours
        # first sort the list
        # [1, 2, 3, 4] h = 9
        # then find the maximum value
        sortedPiles = sorted(piles)
        maxRate = sortedPiles[-1]
        minRate = 1
        bestRate = maxRate
        while(minRate <= maxRate):
            midRate = (maxRate + minRate) // 2
            time = 0
            # calculate time to complete all piles with mid rate
            for i in range(len(piles)):
                pile = piles[i]
                time += math.ceil(pile / midRate)
            
            # set minRate and maxRate
            if(time <= h):
                # we finished with time to spare, save bestRate and try a smaller rate
                bestRate = midRate
                maxRate = midRate - 1
            else:
                # we didn't finish in time, we need a bigger rate
                minRate = midRate + 1
            
        return bestRate
           
