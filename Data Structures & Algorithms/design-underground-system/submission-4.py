class UndergroundSystem:
    def __init__(self):
        self.id_checkin = {}
        self.route_stats = defaultdict(lambda: [0, 0])
        
    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.id_checkin[id] = (stationName, t)
        
    def checkOut(self, id: int, stationName: str, t: int) -> None:
        startStation, startTime = self.id_checkin[id]
        route = (startStation, stationName)
        self.route_stats[route][0] += t - startTime
        self.route_stats[route][1] += 1
        del self.id_checkin[id]
        
    def getAverageTime(self, startStation: str, endStation: str) -> float:
        route = (startStation, endStation)
        duration = self.route_stats[route][0]
        cnt = self.route_stats[route][1]
        return duration / cnt
        
