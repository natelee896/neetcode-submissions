class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []

        def backtrack(start, path, curr_sum):
            if curr_sum == target:
                result.append(path.copy())
                return 
            for i in range(start, len(nums)):
                if curr_sum + nums[i] > target:
                    continue
                path.append(nums[i])
                backtrack(i, path, curr_sum + nums[i]) 
                path.pop()

        backtrack(0, [], 0)
        return result