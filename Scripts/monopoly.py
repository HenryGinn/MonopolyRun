import json
from pathlib import Path
import warnings

import numpy as np
import pandas as pd

from graph import Graph
from server import Server
from solver import Solver


class Monopoly():

    time_limit = 70 * 60
    terminal = "Metropolis"
    stopping_at_place_penalty = 10
    elevation_gain_penalty = 0.5
    elevation_loss_reward = 0.3
    speed = 25/9 # 10 kmph

    def __init__(self, name):
        self.set_name(name)
        self.set_paths()

    def set_name(self, name):
        if name is not None:
            self.name = str(name)
        else:
            self.name = None

    def set_paths(self):
        self.set_main_paths()
        if self.name is not None:
            self.set_source_paths()
            self.set_output_paths()
            self.create_output_folder()

    def set_main_paths(self):
        self.base_path = Path(__file__).resolve().parent.parent
        self.source_path = self.base_path / "Sources"
        self.style_path = self.source_path / "style.json"
        self.region_path = self.source_path / "region.json"
        self.base_output_path = self.base_path / "Output"
        self.elevation_path = self.source_path / "Elevation.tif"

    def set_source_paths(self):
        self.data_path = self.base_path / "Data" / self.name
        self.places_path = self.data_path / "Places.csv"
        self.places_source_path = self.data_path / "PlacesSource.csv"
        self.groups_path = self.data_path / "Groups.csv"
        self.routes_path = self.data_path / "Routes.json"

    def set_output_paths(self):
        self.output_path = self.base_output_path / self.name
        self.indicators_path = self.output_path / "Indicators.csv"
        self.solutions_path = self.output_path / "Solutions.csv"
        self.solution_routes_path = self.output_path / "Routes.csv"

    def create_output_folder(self):
        if not self.output_path.exists():
            if self.name is not None:
                self.output_path.mkdir()

    def setup(self):
        self.setup_graph()
        self.setup_solver()
        self.setup_server()

    def reset(self):
        self.solver.reset()
        self.load_style()


    # Graph

    def setup_graph(self):
        self.set_graph()
        self.graph.set_graph()
        self.graph.set_board_data()
        self.graph.set_elevation_map()
        self.set_routes()
        self.load_style()

    def set_graph(self):
        self.graph = Graph(self)

    def set_routes(self):
        if self.routes_path.exists():
            self.load_routes()
        else:
            self.graph.construct_routes()

    def load_routes(self):
        with open(self.routes_path, "r") as file:
            self.routes = json.load(file)

    def load_style(self):
        with open(self.style_path) as file:
            self.style = json.load(file)


    # Solver

    def setup_solver(self):
        self.set_solver()
        self.solver.set_quantities()
        self.solver.set_initial_constraints()
        self.initialise_outputs()

    def set_solver(self):
        self.solver = Solver(self)

    def solve(self):
        self.solver.solve()


    # Drawing map

    # This is included only for consistency with other setup methods.
    def setup_server(self):
        self.set_server()

    def set_server(self):
        self.server = Server(self)

    def run(self):
        self.server.run()

    def draw(self):
        self.graph.draw()


    # Output

    def initialise_outputs(self):
        self.indicators = pd.DataFrame(index=self.solver.columns[:-1])
        self.solutions = pd.DataFrame()
        route_columns = ["Speed (m/s)", "Order ID", "Place"]
        self.solution_routes = pd.DataFrame(columns=route_columns)

    def update_outputs(self):
        self.indicators.loc[:, self.speed] = self.solver.values
        self.solutions = pd.concat(
            (self.solutions,
             self.solver.get_summary())
            ).reset_index(drop=True)
        self.add_route_to_output()

    def add_route_to_output(self):
        self.drop_existing_route()
        route = self.graph.routes_vertices[0]
        route = pd.DataFrame({
            "Speed (m/s)": np.ones(len(route))*self.speed,
            "Order ID": np.arange(len(route)),
            "Place": route})
        self.solution_routes = pd.concat((self.solution_routes, route))

    def drop_existing_route(self):
        self.solution_routes.drop(
            self.solution_routes["Speed (m/s)"] == self.speed,
            inplace=True,
            errors='ignore')

    def save(self):
        self.indicators.to_csv(self.indicators_path)
        self.solutions.sort_values(
            "Speed (m/s)"
            ).to_csv(self.solutions_path, index=False)
        self.solution_routes.sort_values(
            ["Speed (m/s)", "Order ID"]
            ).to_csv(self.solution_routes_path, index=False)

    def load(self):
        self.load_indicators()
        self.load_solutions()
        self.load_solution_routes()

    def load_indicators(self):
        try:
            self.indicators = pd.read_csv(self.indicators_path, index_col=["Type", "Item"])
            self.indicators.columns = self.indicators.columns.astype("float64")
        except:
            warnings.warn(f"Could not load Indicators.csv for {self.name}")

    def load_solutions(self):
        try:
            self.solutions = pd.read_csv(self.solutions_path)
        except:
            warnings.warn(f"Could not load Solutions.csv for {self.name}")

    def load_solution_routes(self):
        try:
            self.solution_routes = pd.read_csv(self.solution_routes_path)
        except:
            warnings.warn(f"Could not load Routes.csv for {self.name}")

    def set_solution(self, speed):
        self.speed = speed
        self.solver.set_edge_weight()
        self.solver.values = self.indicators.loc[:, speed].values
        self.solver.parse_solution()
        self.graph.set_routes_vertices()
