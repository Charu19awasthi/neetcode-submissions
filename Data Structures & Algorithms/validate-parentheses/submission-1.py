class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matching = {
            ')': '(',
            ']': '[',
            '}': '{'
        }

        for char in s:
            if char in "([{":
                stack.append(char)
            else:
                # No opening bracket to match this closing bracket
                if not stack:
                    return False

                # The most recent opening bracket must match
                if stack.pop() != matching[char]:
                    return False

        # All opening brackets must have been closed
        return len(stack) == 0
