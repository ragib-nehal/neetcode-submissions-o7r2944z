class Solution:
    def rob(self, nums: List[int]) -> int:
        # Each element in the list represents a house, and the value, nums[i] is the 
        # amount of money inside each house
        # Goal: return the max amount of money we can rob, without alerting the police
        # we can use a decision tree to visualize our choices 
        # Here's a way to think about it: 
        # rob = max(nums[0]+rob[2:n], rob[1:n]) -> notice the recurrence relation

        # we only need to keep the last 2 maxes we need to rob from
        # so imagine [rob1, rob2, n, n+1, ...]
        rob1, rob2 = 0, 0

        for num in nums:
            # max we can rob up until num
            temp = max(num + rob1, rob2)
            rob1 = rob2
            rob2 = temp
        
        return rob2 # because it's updated to our temp (the max) variable





