class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # PATTERN: Sliding Window (same direction). Both pointers only move right.
        #   l = the buy day (cheapest price found so far)
        #   r = the sell day (today, the day we're checking)
        #
        # WHY IT WORKS: you must buy before you sell, so we walk the days in order.
        # The best buy day for any sell day is the cheapest day before it.
        # If we hit a new cheapest day, every future sale does better buying there,
        # so we never need to look back at the old buy day again.
        #
        # BRUTE FORCE would check every buy/sell pair: O(n^2).
        # This visits each day once: Time O(n). Only 3 variables: Space O(1).

        l, r = 0, 1         # buy on day 0, first possible sell is day 1
        max_profit = 0      # if prices only fall, we never trade, so the answer is 0

        while r < len(prices):          # r walks every day once
            if prices[l] < prices[r]:
                # Today's price is higher than our buy price, so selling today makes money.
                # Keep it only if it beats the best profit we've seen.
                profit = prices[r] - prices[l]
                max_profit = max(max_profit, profit)
            else:
                # Today is as cheap or cheaper than our buy day.
                # Today becomes the new buy day: l jumps forward to r.
                # (l never goes backward and never passes r.)
                l = r

            r += 1          # always move the sell day forward one day

        return max_profit