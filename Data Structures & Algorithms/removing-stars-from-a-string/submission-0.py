class Solution:
    def removeStars(self, s: str) -> str:
        
        stack = []
        for character in s:
            if character != "*":
                stack.append(character)
            elif len(stack) != 0:
                stack.pop()
        return "".join(stack)
