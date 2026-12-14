"""India Train Journey Planner - SAMPLE data for learning/demo purposes only.
Distances, trains and fares below are illustrative estimates, not live IRCTC data."""
from dataclasses import dataclass

# Sample network: city -> {neighbour: distance_km}
ROUTES={"Delhi":{"Jaipur":308,"Agra":233,"Lucknow":556},
        "Jaipur":{"Delhi":308,"Ahmedabad":683,"Udaipur":393},
        "Agra":{"Delhi":233,"Bhopal":605},
        "Lucknow":{"Delhi":556,"Patna":536},
        "Ahmedabad":{"Jaipur":683,"Mumbai":493,"Vadodara":106},
        "Vadodara":{"Ahmedabad":106,"Mumbai":392},
        "Mumbai":{"Ahmedabad":493,"Vadodara":392,"Pune":192,"Nagpur":837},
        "Pune":{"Mumbai":192,"Hyderabad":559},
        "Hyderabad":{"Pune":559,"Bengaluru":612,"Chennai":715},
        "Bengaluru":{"Hyderabad":612,"Chennai":362},
        "Chennai":{"Bengaluru":362,"Hyderabad":715},
        "Bhopal":{"Agra":605,"Nagpur":398},
        "Nagpur":{"Bhopal":398,"Mumbai":837},
        "Patna":{"Lucknow":536},
        "Udaipur":{"Jaipur":393}}
CLASS_RATE={"sleeper":0.65,"3ac":1.65,"2ac":2.35,"chair":1.15}  # sample Rs per km
AVG_SPEED=55  # km/h sample average including halts

def shortest_route(start,end):
    """Dijkstra over the sample network."""
    import heapq
    dist={start:0}; prev={}; pq=[(0,start)]
    while pq:
        d,city=heapq.heappop(pq)
        if city==end: break
        if d>dist.get(city,1e18): continue
        for nb,km in ROUTES.get(city,{}).items():
            nd=d+km
            if nd<dist.get(nb,1e18): dist[nb]=nd; prev[nb]=city; heapq.heappush(pq,(nd,nb))
    if end not in dist: return None,None
    path=[end]
    while path[-1]!=start: path.append(prev[path[-1]])
    return list(reversed(path)),dist[end]

def plan(start,end,travel_class="3ac",passengers=1):
    path,km=shortest_route(start,end)
    if not path: return None
    hours=km/AVG_SPEED
    fare=round(km*CLASS_RATE[travel_class.lower()]*passengers)
    return {"route":" -> ".join(path),"distance_km":km,"duration_h":round(hours,1),
            "class":travel_class.upper(),"passengers":passengers,"fare_estimate_inr":fare,
            "note":"Sample estimate only - check IRCTC for live trains and fares."}

def main():
    print("=== India Train Journey Planner (demo, SAMPLE data) ===")
    for start,end,cls,pax in [("Delhi","Mumbai","3ac",2),("Jaipur","Bengaluru","sleeper",1),("Delhi","Chennai","2ac",1)]:
        p=plan(start,end,cls,pax)
        print(f"\n{start} to {end} ({p['class']}, {p['passengers']} passenger(s))")
        print(f" Route: {p['route']}")
        print(f" Distance: {p['distance_km']} km | Duration: ~{p['duration_h']} h | Fare estimate: Rs {p['fare_estimate_inr']}")
        print(" ",p["note"])

if __name__=="__main__":
    main()
