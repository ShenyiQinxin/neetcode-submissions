class Solution:
    def __init__(self):
        self.code_url = {}
        self.counter = 0
        self.prefix = 'https://tinyURL/'
        
    def encode(self, longUrl: str) -> str:
        self.code_url[self.counter] = longUrl
        shortURL = self.prefix + str(self.counter)
        self.counter += 1
        return shortURL
        
    def decode(self, shortUrl: str) -> str:
        code = int(shortUrl[len(self.prefix):])
        # print(shortUrl[len(self.prefix):])
        return self.code_url[code]

        
