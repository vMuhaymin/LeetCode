class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
            st = []
            res= []
            for i in range(len(temperatures)-1 , -1 , -1):
                if not st :
                    st.append(i)
                    res.append(0)
                else:
                    while st and temperatures[i] >= temperatures[st[-1]]:
                        idx = st.pop()
                    if not st :
                        st.append(i)
                        res.append(0)
                    else:
                        res.append(st[-1] - i)
                        st.append(i)
            res.reverse()
            return res

sol = Solution()
print(f"Sol = {sol.dailyTemperatures(temperatures =[30, 40, 50, 60])}")