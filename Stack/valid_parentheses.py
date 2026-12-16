class Solution(object):
    def isValid(self, s):
        st=[]
        for i in s:
            if i in "({[":
                st.append(i)
            else:
                if len(st)==0:
                    return False
                if i==")":
                    if st.pop()!="(":
                        return False
                if i=="}":
                    if st.pop()!="{":
                        return False
                if i=="]":
                    if st.pop()!="[":
                        return False
        return len(st)==0
