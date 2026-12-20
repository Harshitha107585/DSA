class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        score = 0
        count = {}
        for ch in word:
            if ch in chars:
                i = chars.index(ch)
                count[ch] = count.get(ch,0)+1
                if count[ch] <= limits[i]:
                    score += 1
        return score           