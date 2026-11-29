class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = []
        for string in strs:
            ans.append(str(len(string)) + "#" +string)
        return "".join(ans)

    def decode(self, s: str) -> List[str]:
        ans = []
        start = 0
        while start < len(s):
            delimeter = s.find("#", start)
            length = int(s[start: delimeter])
            start = delimeter + 1
            end = start + length
            ans.append(s[start: end])
            start = end
        return ans