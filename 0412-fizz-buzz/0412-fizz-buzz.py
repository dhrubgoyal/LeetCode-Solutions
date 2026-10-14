class Solution(object):
    def fizzBuzz(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        op = []
        for i in range(1, n+1):
            if i % 3 ==0 and i % 5 ==0 :
                op.append("FizzBuzz")
            elif i % 3 ==0:
                op.append("Fizz")
            elif i % 5 ==0:
                op.append("Buzz")
            else:
                op.append(str(i))
        return op
        