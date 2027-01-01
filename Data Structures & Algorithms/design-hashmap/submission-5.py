class MyHashMap:

    def __init__(self):
        self.capacity = 1000
        self.buckets = [[] for _ in range(self.capacity)]    

    def put(self, key: int, value: int) -> None:
        idx = key % self.capacity
        bucket = self.buckets[idx]
        for e in bucket:
            if e[0] == key:
                e[1] = value
                return
        bucket.append([key, value])

    def get(self, key: int) -> int:
        idx = key % self.capacity
        bucket = self.buckets[idx]
        for e in bucket:
            if e[0] == key:
                return e[1]
        return -1
        

    def remove(self, key: int) -> None:
        idx = key % self.capacity
        bucket = self.buckets[idx]
        for e in bucket:
            if e[0] == key:
                bucket.remove(e)
                return
        
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)