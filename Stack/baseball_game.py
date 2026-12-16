class Solution:
    def calPoints(self, op: list[str]) -> int:
        st=[]
        for i in op:
            if i[-1].isdigit():
                st.append(int(i))
            if i=="+":
                st.append(st[-1]+st[-2])
            if i=="D":
                st.append(st[-1]*2)
            if i=="C":
                st.pop()
        return sum(st)
        
