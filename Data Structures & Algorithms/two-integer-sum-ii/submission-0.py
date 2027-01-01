class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        start = 0
        stop = len(numbers) - 1

        while start < stop:
            total = numbers[start] + numbers[stop]

            if total == target:
                return[start + 1, stop + 1]
            elif total > target:
                stop -= 1
            else:
                start +=1
        return []