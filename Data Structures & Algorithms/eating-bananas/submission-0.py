class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lower = 1
        upper = max(piles)
        while lower < upper:
            mid = (lower + upper) // 2
            counter = 0
            for pile in piles:
                counter += math.ceil(pile / mid)
            if counter <= h:
                upper = mid
            else:
                lower = mid + 1
        return lower