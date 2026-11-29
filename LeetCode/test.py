class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        res = []
        st = []

        for i in range(len(prices)-1 , -1 , -1):
            if not st:
                st.append(prices[i])
                res.append(prices[i])
            else:
                while st and st[-1] > prices[i]:
                    st.pop()
                if not st :
                    st.append(prices[i])
                    res.append(prices[i])
                else:
                    res.append(prices[i]- st[-1] )
                    st.append(prices[i])
        res.reverse()

        return res

sol = Solution()
print(f" Sol = {sol.finalPrices([10,1,1,6])} ")
