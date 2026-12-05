class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for ch in s:
            if stack:
                top = ord(stack[-1]) - 97
                cur = ord(ch) - 97

                prev = (top - 1 + 26) % 26
                nxt = (top + 1) % 26

                if cur in (prev, nxt):
                    stack.pop()
                else:
                    stack.append(ch)

            else:
                stack.append(ch)

        return ''.join(stack)