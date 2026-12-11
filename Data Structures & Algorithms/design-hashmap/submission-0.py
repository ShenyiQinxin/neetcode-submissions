class MyHashMap:

    def __init__(self):
        self.buckets = [[] * 1 for _ in range(10000)] # 0-9999

        
    def put(self, key: int, value: int) -> None:
        idx = key % 10000 # keep the last 4 digits
        bucket = self.buckets[idx]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                break       
        else:
            bucket.append([key, value])
        
        

    def get(self, key: int) -> int:
        idx = key % 10000
        bucket = self.buckets[idx]
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return -1


        

    def remove(self, key: int) -> None:
        idx = key % 10_000
        bucket = self.buckets[idx]
        for pair in bucket:
            if pair[0] == key:
                bucket.remove(pair)
        


        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)