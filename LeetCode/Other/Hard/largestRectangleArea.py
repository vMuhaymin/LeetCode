class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:

        st = []
        max_area = 0

        for i , height in enumerate(heights) :    
            if not st:
                st.append([i , heights[i]])
            #Check the top of the stack's height
            elif st[-1][1]<= height:
                    st.append([i , height])
            else:
                while st and st[-1][1] > height:
                      idx , prvH = st.pop()
                      max_area = max( max_area , prvH * (i - idx))
                if height != 0 :
                    st.append( [idx , height]) #Add the current top's stack index, and maintain the height 
        #For the rest of the stack, Calulcate the hight that extended to the end
        while st : 
            idx , height = st.pop()
            max_area = max( max_area , height * (len(heights) - idx)) 

        return max_area  

sol = Solution()
# 1st Case : [2,1,5,6,2,3]
print(f"Sol = {sol.largestRectangleArea(heights =[2,1,5,6,2,3])}") 
#2nd Case   : [2,1,2] # 3
print(f"Sol = {sol.largestRectangleArea(heights =[2,1,2])}") 
#2nd Case   : [1,2,3,4,1] # 6

#3rd case ##6
print(f"Sol = {sol.largestRectangleArea(heights =[4,2,0,3,2,5])}") 