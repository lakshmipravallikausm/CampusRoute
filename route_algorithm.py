
from collections import deque

# Campus location connections
CAMPUS_ROUTES = {
    "Main Gate": ["Admin Office", "Parking Area"],
    "Admin Office": ["Main Gate", "Principal Office", "Library"],
    "Principal Office": ["Admin Office", "Auditorium"],
    "Library": ["Admin Office", "Computer Lab", "Canteen"],
    "Computer Lab": ["Library", "Classrooms"],
    "Classrooms": ["Computer Lab", "Science Lab"],
    "Science Lab": ["Classrooms", "Canteen"],
    "Canteen": ["Library", "Science Lab", "Auditorium"],
    "Auditorium": ["Canteen", "Principal Office"],
    "Parking Area": ["Main Gate"]
}


def find_shortest_route(source, destination):
    if source == destination:
        return [source]

    if source not in CAMPUS_ROUTES or destination not in CAMPUS_ROUTES:
        return None

    queue = deque([[source]])
    visited = {source}

    while queue:
        path = queue.popleft()
        current = path[-1]

        for neighbor in CAMPUS_ROUTES[current]:
            if neighbor not in visited:
                new_path = path + [neighbor]

                if neighbor == destination:
                    return new_path

                visited.add(neighbor)
                queue.append(new_path)

    return None
