def reverse_text(text: str) -> str:
    """Return reversed text"""
    listed_text = list(text)
    n = len(listed_text)
    start = 0

    while start < n:

        if listed_text[start].isspace():
            start += 1
            continue

        end = start
        while end < n and not listed_text[end].isspace():
            end += 1

        left = start
        right = end - 1

        while left < right:
            if not listed_text[left].isalpha():
                left += 1
                continue

            if not listed_text[right].isalpha():
                right -= 1
                continue

            listed_text[left], listed_text[right] = listed_text[right], listed_text[left]
            left += 1
            right -=1

        start = end

    return "".join(listed_text)

if __name__=="__main__":
    print(reverse_text("a1bcd efg!h"))