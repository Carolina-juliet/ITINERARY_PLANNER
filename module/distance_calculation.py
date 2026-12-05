import pandas as pd
from geopy.distance import geodesic
def calculation(place1, place2):
    coordinate1=(place1["latitude"], place1["longitude"])
    coordinate2=(place2["latitude"], place2["longitude"])
    distance=geodesic(coordinate1, coordinate2).kilometers
    return round(distance, 2)

def optimize_route(data):

    # Make a working copy
    places = data.dropna(
        subset=["latitude", "longitude"]
    ).copy()

    places["latitude"] = pd.to_numeric(
        places["latitude"], errors="coerce"
    )

    places["longitude"] = pd.to_numeric(
        places["longitude"], errors="coerce"
    )

    places=places.dropna(subset=["latitude", "longitude"])

    if places.empty:
        print("No attractions with valid coordinates.")
        return

    # Start with the first attraction
    current = places.iloc[0]

    unvisited = places.drop(index=current.name).copy()

    route = [current]
    total_distance = 0

    # Find the nearest unvisited attraction each time
    while not unvisited.empty:

        nearest_index = None
        nearest_distance = float("inf")

        for index, candidate in unvisited.iterrows():

            distance = calculation(current, candidate)

            if distance < nearest_distance:
                nearest_distance = distance
                nearest_index = index

        next_place = unvisited.loc[nearest_index]

        route.append(next_place)
        total_distance += nearest_distance

        current = next_place
        unvisited = unvisited.drop(index=nearest_index)

    # Display optimized route
    print("\n===== WANDERAI OPTIMIZED ROUTE =====")

    for number, place in enumerate(route, start=1):
        print(number, ".", place["place_name"])

    print("\nTotal straight-line distance:",
          round(total_distance, 2), "KM")

    return route

def group_nearby_places(data, max_distance=5):

    places = data.copy()

    places["latitude"] = pd.to_numeric(
        places["latitude"], errors="coerce"
    )
    places["longitude"] = pd.to_numeric(
        places["longitude"], errors="coerce"
    )

    places = places.dropna(
        subset=["latitude", "longitude"]
    )

    if places.empty:
        print("No valid coordinates available.")
        return

    groups = []
    
    while not places.empty:
        first = places.iloc[0]
        group = [first["place_name"]]

        remaining = places.drop(index=first.name)

        for index, place in remaining.iterrows():
            distance = calculation(first, place)

            if distance <= max_distance:
                group.append(place["place_name"])

        groups.append(group)
        places = remaining[
            ~remaining.index.isin(
                [i for i, place in remaining.iterrows()
                 if calculation(first, place) <= max_distance]
            )
        ]

    print("\n===== NEARBY ATTRACTION GROUPS =====")

    for number, group in enumerate(groups, start=1):
        print("\nGroup", number)
        for place in group:
            print("-", place)

    return groups

if __name__ == "__main__":
    data = pd.read_csv("data/attractions.csv")
    data = data[
        data["destination"].str.strip().str.lower() == "ooty"
    ].copy()

    group_nearby_places(data)
    
