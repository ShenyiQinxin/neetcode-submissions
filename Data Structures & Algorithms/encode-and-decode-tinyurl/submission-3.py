class Solution:
    def __init__(self):
        self.code_url = {}
        self.counter = 0
        self.perfix = "https://tinyUrl/"
        
    def encode(self, longUrl: str) -> str:
        self.code_url[self.counter] = longUrl
        shortUrl = self.perfix + str(self.counter)
        self.counter += 1
        return shortUrl
        
    def decode(self, shortUrl: str) -> str:
        code = int(shortUrl[len(self.perfix):])
        return self.code_url[code]
        
