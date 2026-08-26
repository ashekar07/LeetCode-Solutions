class Solution:
    def isValid(self, s: str) -> bool:
        stk=[]
        mp={
            ')':'(',']':'[','}':'{'
        }
        for ch in s:
            if ch in '({[':
                stk.append(ch)
            else:
                if not stk:
                    return False
                elif stk[-1]!=mp[ch]:
                    return False
                stk.pop()
        if len(stk)==0:
            return True
        else:
            return False
        