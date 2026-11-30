class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:

        st = []
        max_area = 0

        for i , height in enumerate(heights) :    
            if not st:
                st.append([i , heights[i]])
            elif st[-1][1]<= height:
                    print(f" i = {i}, height = {height}")
                    st.append([i , height])
            else:
                while st and heights[st[-1][0]] > height:
                      idx , prvH = st.pop()
                      max_area = max( max_area , prvH * (i - idx))
                st.append( [idx , height])
                # print(f" idx = {idx} and for Height = {height} , i = {i}")   
            print(f"st = {st}")   

        while st :
            idx , height = st.pop()
            print(f"Stack content= {idx} , {height}")
            max_area = max( max_area , height * (len(heights) - idx))

        return max_area  

sol = Solution()
# 1st Case : [2,1,5,6,2,3]
print(f"Sol = {sol.largestRectangleArea(heights =[2,1,5,6,2,3])}") 
#2nd Case   : [2,1,2] # 3
# print(f"Sol = {sol.largestRectangleArea(heights =[2,1,2])}") 
#2nd Case   : [1,2,3,4,1] # 6
# print(f"Sol = {sol.largestRectangleArea(heights =[1,2,3,4,1])}") 