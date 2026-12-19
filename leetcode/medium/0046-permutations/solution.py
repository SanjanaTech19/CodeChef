class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        permutations = []
        for num in nums:
            if not permutations:
                permutations.append([num])
            else:
                new_permutations = []
                for perm in permutations:
                    for i in range(len(perm)+1):
                        new_permutations.append(perm[:i]+[num]+perm[i:])
                    permutations = new_permutations
        return permutations
