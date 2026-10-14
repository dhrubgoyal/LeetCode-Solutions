class Solution(object):
    def smallestSubsequence(self, s):
        """
        :type s: str
        :rtype: str
        """
        last_index = {}
        for index, char in enumerate(s):
            last_index[char] = index

        stack = []
        added_to_stack = set()

        for index, char in enumerate(s):
            if char in added_to_stack:
                continue

            while stack:
                top_char = stack[-1]
                if char < top_char and index < last_index[top_char]:
                    stack.pop()
                    added_to_stack.remove(top_char)
                else:
                    break

            stack.append(char)
            added_to_stack.add(char)

        return "".join(stack)