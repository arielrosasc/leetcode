class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        visto = {}
        doble = 0

        for i in nums:
            if i in visto:
                doble = i
            visto.add(i)

        return doble