class Solution(object):
    def removeOuterParentheses(self, s):
        st=[]
        ans=""
        for i in s:
            if i=="(":
                if len(st)==0:
                    st.append(i)
                else:
                    st.append(i)
                    ans=ans+i

            if i==")":
                if len(st)==1:
                    st.pop()
                else:
                    st.pop()
                    ans=ans+i
        return ans
