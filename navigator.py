import networkx as nx
import pyttsx3
from map_data import zones

class SmartNavigator:
    def __init__(self):
        self.graph = nx.Graph()
        self.create_map()

    def create_map(self):
        routes = [
            ("Entrance", "Stairs"),
            ("Stairs", "Floor1"),
            ("Floor1", "ConferenceRoom"),
            ("Floor1", "Lab"),
            ("Lab", "Washroom")
        ]

        for a, b in routes:
            self.graph.add_edge(a, b, weight=1)

    def update_weights(self, crowd_data):
        for a, b in self.graph.edges():
            crowd = crowd_data.get(b, "low")

            if crowd == "high":
                self.graph[a][b]["weight"] = 5
            elif crowd == "medium":
                self.graph[a][b]["weight"] = 3
            else:
                self.graph[a][b]["weight"] = 1

    def find_path(self, start, end):
        if start not in zones or end not in zones:
            raise ValueError(f"Invalid start or end node: {start}, {end}")

        return nx.shortest_path(self.graph, start, end, weight="weight")