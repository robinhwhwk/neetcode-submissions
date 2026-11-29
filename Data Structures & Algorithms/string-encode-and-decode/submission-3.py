class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return None
        res = "!#####!".join(strs)
        return res

    def decode(self, s: str) -> List[str]:
        if s == "":
            return [""]
        if not s:
            return []
        strings = s.split("!#####!")
        return strings
