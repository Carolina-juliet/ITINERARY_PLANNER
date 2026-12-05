from module.recommendations import recommend_values
def plan(destination, preference, budget, days):
    result=recommend_values(destination, preference, budget)
    if result is None or result.empty:
        print("No recommendations found")
        return
    itenerary={}
    for day in range(1, days+1):
        itenerary[day]=[]
    places=result.to_dict("records")
    for index, place in enumerate(places):
        day_number=(index%days)+1
        itenerary[day_number].append(place)
    for day, attractions in itenerary.items():
        print("ITENERARY")
        print("Day ",day)
        for places in attractions:
            print("place name : ", places["place_name"])
            print("entry cost :", places["entry_cost_inr"])
            print("Indoor/Outdoor : ", places["indoor_outdoor"])
    return itenerary