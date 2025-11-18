class Solution:
    def compress(self, chars: List[str]) -> int:
        n = len(chars)
        write = 0
        i = 0

        while i < n:
            char = chars[i]
            count = 0

            while i < n and chars[i] == char:
                count += 1
                i += 1

            chars[write] = char
            write += 1

            if count > 1:
                count = str(count)
                for d in count:
                    chars[write] = d
                    write += 1
        return write