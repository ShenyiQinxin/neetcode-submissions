class Solution:
    def __init__(self):
        self.code_url = {}
        self.counter = 0
        self.prefix = 'http://tinyurl.com/'

    def encode(self, longUrl: str) -> str:
        self.code_url[self.counter] = longUrl
        shortUrl = self.prefix + str(self.counter)
        self.counter += 1
        return shortUrl


        
    def decode(self, shortUrl: str) -> str:
        code = shortUrl[len(self.prefix):]
        return self.code_url[int(code)]
        
