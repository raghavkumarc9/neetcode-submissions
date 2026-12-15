class Solution:
    def isValid(self, s: str) -> bool:
        store = {
            '}': '{',
            ']': '[',
            ')': '(',
        }
        stack_store = []
        for i in s:
            if i in store.keys() and len(stack_store) == 0:
                return False
            elif i in store.values():
                stack_store.append(i)
            elif i in store.keys():
                if (stack_store[-1]) == store[i]:
                    stack_store.pop()
                else: 
                    return False
        if len(stack_store) == 0:
            return True
        return False
            