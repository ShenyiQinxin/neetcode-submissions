class UndergroundSystem:
    def __init__(self):
        self.id_checkin = {}
        self.route_stats = defaultdict(lambda: [0, 0])
        
    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.id_checkin[id] = (stationName, t)
        
        
    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start_station, start_time = self.id_checkin[id]
        route = (start_station, stationName)
        self.route_stats[route][0] += t - start_time
        self.route_stats[route][1] += 1 
        
    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total_duration, cnt = self.route_stats[(startStation, endStation)]
        return total_duration / cnt
        
