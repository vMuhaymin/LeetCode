class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        res = []
        st = []

        for i in range(len(prices)-1 , -1 , -1):
            if not st:
                st.append(prices[i])
                res.append(prices[i])
            else:
                prv = st.pop()
                if prv <= prices[i]:
                        res.append(prices[i] - prv)
                        st.append(prv)
                else:
                    while st and prv > prices[i] :
                        prv = st.pop()
                        if prv <= prices[i]:
                            res.append(prices[i] - prv)
                            st.append(prv)
                    st.append(prices[i])
        return res

sol = Solution()
print(f" Sol = {sol.finalPrices([8,4,6,2,3])} ")
