class Solution:
    def isSumEqual(self, firstWord: str, secondWord: str, targetWord: str) -> bool:
        first = second = target = ''
        for ch in firstWord:
            first += str(ord(ch) - 97)
        for ch in secondWord:
            second += str(ord(ch) - 97)
        for ch in targetWord:
            target += str(ord(ch) - 97)

        return int(first) + int(second) == int(target)