# class Solution:
#     def minLights(self, lights: list[int]) -> int:
#         n = len(lights)
#         addlights = [0] * n
#         for i in range(n):
#             if lights[i] > 0:
#                 v = lights[i]
#                 left = max(0, i - v)
#                 right = min(n - 1, i + v)
#                 for x in range(left, right + 1):
#                     addlights[x] = 1

#         additional_lights = 0
#         j = 0
#         zeros = 0
#         while j < n:
#             if addlights[j] == 0:
#                 zeros += 1
#             else:
#                 if zeros > 0:
#                     additional_lights += (zeros + 2) // 3
#                     zeros = 0
#             j += 1

#         # Handle trailing zeros at the end of the road
#         if zeros > 0:
#             additional_lights += (zeros + 2) // 3

#         return additional_lights





class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        additional_lights = 0
        cur = 0
        zeros = 0

        for j in range(n):
            cur += diff[j]
            if cur == 0:
                zeros += 1
            else:
                if zeros > 0:
                    additional_lights += (zeros + 2) // 3
                    zeros = 0

        if zeros > 0:
            additional_lights += (zeros + 2) // 3

        return additional_lights