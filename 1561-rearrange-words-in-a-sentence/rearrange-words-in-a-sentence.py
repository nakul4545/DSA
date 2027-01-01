class Solution:
    def arrangeWords(self, text: str) -> str:
        text = text.split(" ")
        text = sorted(text, key = lambda x: len(x))
        text = " ".join(text)
        return text.capitalize()