class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        """
        Check whether any value appears at least twice in the list.

        Approach: iterate through the list once, storing each number in a set.
        Sets have O(1) average lookup, so we can check whether a number was
        already seen without scanning the list again.

        Time complexity: O(n) - each element is visited once.
        Space complexity: O(n) - in the worst case (no duplicates), all
        elements are stored in the set.
        """
        set_aux = set()
        for num in nums:
            if num in set_aux:
                return True
            set_aux.add(num)
        return False