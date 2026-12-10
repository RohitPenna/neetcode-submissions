class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:

        left = max(weights)
        right = sum(weights)

        def count(capacity):

            day = 0
            tot = 0

            for i in range(len(weights)):
                
                if tot + weights[i] > capacity:
                    day += 1
                    tot = weights[i]
                else:
                    tot += weights[i]
            
            if tot > 0:
                day += 1
            
            return day <= days
        
        while left < right:

            mid = (left + right) // 2

            if count(mid):
                right = mid
            else:
                left = mid + 1
        
        return left