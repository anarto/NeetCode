class Solution:

    def encode(self, strs: List[str]) -> str:

        if len(strs) == 0:
            return ""

        encoded = []
        for i in range(len(strs)):
            encoded.append(str(len(strs[i])))
        return ":".join(encoded) + "#" + "".join(strs)

    def decode(self, s: str) -> List[str]:
        if s == "":
            return []
        else:
            m = s.index("#")
            b = s[:m]
            a = s[m + 1:]

            o = []
            cursor = 0
            for length in map(int, b.split(":")):
                o.append(a[cursor: cursor + length])
                cursor += length
            print(o)

            return o
