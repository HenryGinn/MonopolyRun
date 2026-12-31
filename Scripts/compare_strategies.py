import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from monopoly import Monopoly


def main():
    points = [
        get_points_regular(),
        get_points_groups_only(),
        get_points_no_groups(),
        get_points_most_squares()]
    monopoly = get_monopoly()
    points = get_points(monopoly, *points)
    points = add_deficit_to_optimal(points)
    save_points(monopoly, points)
    
def get_points_no_groups():
    monopoly = Monopoly("2026 No Group Bonus")
    monopoly.setup()
    monopoly.load()
    points_from_groups = get_points_from_groups(monopoly)
    points_no_groups = monopoly.solutions["Points"].copy()
    points_no_groups += points_from_groups
    points_no_groups.rename("No Weight Towards Groups", inplace=True)
    return points_no_groups

def get_points_groups_only():
    monopoly = Monopoly("2026 Only Group Bonus")
    monopoly.setup()
    monopoly.load()
    points_from_squares = get_points_from_squares(monopoly)
    points_groups_only = monopoly.solutions["Points"].copy()
    points_groups_only += points_from_squares
    points_groups_only.rename("Only Weight Towards Groups", inplace=True)
    return points_groups_only

def get_points_most_squares():
    monopoly = Monopoly("2026 Equal Value Places")
    monopoly.setup()
    monopoly.load()
    points_from_squares = get_points_from_squares(monopoly)
    points_from_groups = get_points_from_groups(monopoly)
    points_most_squares = pd.Series(
        data=points_from_squares + points_from_groups)
    points_most_squares.rename("Equal Value Places", inplace=True)
    return points_most_squares

def get_points_regular():
    monopoly = Monopoly("2026")
    monopoly.setup()
    monopoly.load()
    points_regular = monopoly.solutions["Points"]
    points_regular.rename("Regular Weighting", inplace=True)
    return points_regular

def get_monopoly():
    monopoly = Monopoly("2026")
    monopoly.setup()
    monopoly.load()
    return monopoly

def get_points(monopoly, *args):
    points = pd.concat(
        (monopoly.solutions["Speed (m/s)"],
         *args),
        axis=1)
    return points

def add_deficit_to_optimal(points):
    for column in points.columns[2:]:
        points[f"{column} Points Deficit From Optimal"] = (
            points["Regular Weighting"] - points[column])
    return points

def save_points(monopoly, points):
    path = monopoly.output_path / "2026 Comparing Strategies.csv"
    points.to_csv(path, index=False)

def get_points_from_squares(monopoly):
    indicators = monopoly.indicators.reset_index(level=0)
    squares = indicators.loc[indicators["Type"] == "Square"]
    squares.drop(columns="Type", inplace=True)
    squares = squares.multiply(monopoly.squares["Value"].values, axis=0).sum(axis=0)
    points_from_squares = squares.values
    return points_from_squares

def get_points_from_groups(monopoly):
    indicators = monopoly.indicators.reset_index(level=0)
    squares = monopoly.squares.set_index("Square")
    squares = pd.concat((indicators.loc[indicators["Type"] == "Square"], squares), axis=1)
    squares.drop(columns=["Group Name", "Value", "Type"], inplace=True)
    groups = squares.groupby("Group ID").agg(lambda x: np.all(x, axis=0))
    groups = groups.multiply(monopoly.groups["Value"], axis=0).sum(axis=0)
    points_from_groups = groups.values
    return points_from_groups

if __name__ == "__main__":
    main()
