from collections import deque

# ============================================================
# THE CITY MAP
# ============================================================

city_map = {
    "Makkah":  ["Jeddah", "Taif"],
    "Jeddah":  ["Makkah", "Riyadh", "Madinah"],
    "Taif":    ["Makkah", "Riyadh", "Abha"],   # updated
    "Riyadh":  ["Jeddah", "Taif", "Dammam"],
    "Madinah": ["Jeddah", "Yanbu"],            # updated
    "Dammam":  ["Riyadh"],
    "Abha": ["Taif"],
    "Yanbu": ["Madinah"],
}

# ============================================================
# NODE CLASS  (do not change)
# ============================================================

class Node:
    def __init__(self, city, parent=None):
        self.city = city
        self.parent = parent

    def path(self):
        route = []
        current = self
        while current is not None:
            route.append(current.city)
            current = current.parent
        route.reverse()
        return route


# ============================================================
# BFS FUNCTION  (do not change)
# ============================================================

def bfs(start, goal):
    print(f"\n Searching from '{start}' to '{goal}' using BFS...\n")

    start_node = Node(city=start, parent=None)
    frontier = deque()
    frontier.append(start_node)
    explored = set()
    step = 1

    while frontier:
        current_node = frontier.popleft()
        current_city = current_node.city

        print(f"  Step {step}: Visiting '{current_city}'")
        step += 1

        if current_city == goal:
            print(f"\n Goal reached! '{goal}' found.")
            return current_node.path()

        explored.add(current_city)

        for neighbor in city_map[current_city]:
            if neighbor not in explored:
                neighbor_node = Node(city=neighbor, parent=current_node)
                frontier.append(neighbor_node)
                explored.add(neighbor)

    print(" No path found.")
    return None


# ============================================================
# RUN THE SEARCH
# ============================================================

start_city = "Makkah"
goal_city = "Yanbu"


# ============================================================
# MAIN  (do not change)
# ============================================================

if __name__ == "__main__":

    if goal_city == "":
        print(" Please set goal_city in TODO 4 before running!")
    else:
        result = bfs(start_city, goal_city)
        if result:
            print(f"\n Path found ({len(result)-1} steps):")
            print(" -> ".join(result))
        else:
            print("\n No path exists between the two cities.")