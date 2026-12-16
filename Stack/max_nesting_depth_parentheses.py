class Solution(object):
    def maxDepth(self, s):
        t=0
        m=0
        st=[]
        for i in s:
            if i=="(":
                st.append(i)
                t+=1
            if i==")":
                st.pop()
                t-=1
            if t>m:
                m=t
        return m
        
