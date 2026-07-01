import heapq

def get_schedule():
    depots = {
        "depots": [
            {"Id": 1, "mechanicsNum": 3},
            {"Id": 2, "mechanicsNum": 2}
        ]
    }

    vehicles = [
        {"TaskId": 101, "Duration": 5, "Depot": 1},
        {"TaskId": 102, "Duration": 2, "Depot": 1},
        {"TaskId": 103, "Duration": 8, "Depot": 1},
        {"TaskId": 201, "Duration": 3, "Depot": 2},
        {"TaskId": 202, "Duration": 6, "Depot": 2}
    ]

    result = {}

    for depot in depots["depots"]:
        depot_id = depot["Id"]
        mechanics = depot["mechanicsNum"]

        heap = [(0, i) for i in range(mechanics)]
        heapq.heapify(heap)

        depot_vehicles = [v for v in vehicles if v["Depot"] == depot_id]
        depot_vehicles.sort(key=lambda x: x["Duration"], reverse=True)

        assignment = []

        for v in depot_vehicles:
            load, mech = heapq.heappop(heap)
            load += v["Duration"]
            heapq.heappush(heap, (load, mech))

            assignment.append({
                "TaskId": v["TaskId"],
                "Mechanic": mech,
                "TotalLoad": load
            })

        result[depot_id] = assignment

    return result