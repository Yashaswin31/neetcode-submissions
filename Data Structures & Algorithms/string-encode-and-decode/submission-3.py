class Solution:

    def encode(self, strs: List[str]) -> str:
        lengths = []
        for i in range(len(strs)):
            if len(strs[i]) < 10:
                lengths.append(len(list(strs[i])))
            elif len(strs[i]) < 100:
                x = len(strs[i])
                lengths.append(int(x//10))
                lengths.append(int(x%10))
                lengths.append("a")
            else:
                x = len(strs[i])
                lengths.append(int(x//100))
                lengths.append(int((x//10)%10))
                lengths.append(int(x%10))
                lengths.append("b")
        ans = ""
        for i in range(len(strs)):
            ans += strs[i]
        for i in range(len(lengths)):
            ans += str(lengths[i])
        return ans

    def decode(self, s: str) -> List[str]:
        x = list(s)
        lengths = []
        y = 0
        while len(x) > y:
            last = x.pop()
            if last == "a":
                d = 0
                a = int(x.pop())
                b = int(x.pop())
                d += a
                d += 10*b
                lengths.append(d)
                y += d
            elif last == "b":
                d = 0
                a = int(x.pop())
                b = int(x.pop())
                c = int(x.pop())
                d += a
                d += 10*b
                d += 100*c
                lengths.append(d)
                y += d
            else:
                lengths.append(int(last))
                y += int(last)
        a = ""
        ans = []
        while len(lengths) > 0:
            last = lengths.pop()
            for i in range(int(last)):
                b = x.pop(0)
                a += str(b)
            ans.append(a)
            a = ""
        return ans