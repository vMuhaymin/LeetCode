class Solution:
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:
        wasted = 0
        curr = logs.pop(0).split(":")
        st = [[int(curr[0]) , curr[1] , int(curr[2])]]
        print(st)
        res = {}
        for n in range( n ):
            res[n] = 0
        while st:
            curr = logs.pop(0).split(":")
            id , event ,time   = int(curr[0]) , curr[1] , int(curr[2])
            print(f"id = {id}, event = {event}, time = {time}")
            if event =='start':
                st.append([id , event ,time ])
            else:
                prev = st.pop()
                pId , pEvent, pTime = prev 
                diff = time - pTime   + 1
                res[id] = res.get(id) + diff 
                

                n = n - 1 
        return res


sol = Solution()
print(f" Sol = {sol.exclusiveTime(1 , ["0:start:0","0:start:2","0:end:5","0:start:6","0:end:6","0:end:7"])} ")

        