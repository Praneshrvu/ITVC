class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        count = [0] * 26

        for c in s:
            count[ord(c) - ord('a')] += 1

        for c in t:
            index = ord(c) - ord('a')
            count[index] -= 1
            if count[index] < 0:
                return False

        return True


if __name__ == "__main__":
    s = "anagram"
    t = "nagaram"

    obj = Solution()
    print(obj.isAnagram(s, t))
