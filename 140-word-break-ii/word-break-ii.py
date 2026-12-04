class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        from functools import lru_cache
        words = set(wordDict)

        @lru_cache(None)
        def dfs(start):
            if start == len(s):
                return [""]

            result = []

            for end in range(start + 1, len(s) + 1):
                word = s[start:end]

                if word in words:
                    for rest in dfs(end):
                        if rest:
                            result.append(word + " " + rest)
                        else:
                            result.append(word)

            return result

        return dfs(0)
        