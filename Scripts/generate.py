import argparse

import numpy as np

from monopoly import Monopoly


lookup = {
    "2025": {"Start": 0.1, "Stop": 8.1},
    "2025 Simplified": {"Start": 0.1, "Stop": 8.1},
    "2026": {"Start": 0.1, "Stop": 4.8},
    "2026 Stoneleigh 40": {"Start": 4.7, "Stop": 4.8},
    "2026 No Group Bonus": {"Start": 0.1, "Stop": 4.8},
    "2026 Only Group Bonus": {"Start": 0.1, "Stop": 4.8},
    "2026 Equal Value Places": {"Start": 0.1, "Stop": 4.8}}

def main(argv=None):
    args = parse(argv)
    monopoly = Monopoly(args.name)
    monopoly.setup()
    modify_monopoly_based_on_special_cases(monopoly)
    monopoly.load()
    speeds = get_speeds(args, monopoly)
    generate(monopoly, speeds)
    monopoly.save()

def parse(argv):
    parser = argparse.ArgumentParser()
    parse_add_name(parser)
    parse_add_speed(parser)
    args = parser.parse_args(argv)
    return args

def parse_add_name(parser):
    parser.add_argument(
    "name",
    type=str,
    help="Board to be used")

def parse_add_speed(parser):
    parser.add_argument(
        "--speed",
        type=float,
        required=False,
        default=None,
        help="Speed to be generated. Leave blank to generate all")

def modify_monopoly_based_on_special_cases(monopoly):
    match monopoly.name:
        case "2026 No Group Bonus": monopoly.groups["Value"] = 0
        case "2026 Only Group Bonus": monopoly.squares["Value"] = 0
        case "2026 Equal Value Places": set_equal_value_places(monopoly)

def set_equal_value_places(monopoly):
    monopoly.groups["Value"] = 0
    monopoly.squares["Value"] = 1

def get_speeds(args, monopoly):
    if args.speed is None:
        limits = lookup[monopoly.name]
        speeds = np.arange(limits["Start"], limits["Stop"], 0.1)
    else:
        speeds = [args.speed]
    return speeds

def generate(monopoly, speeds):
    for speed in speeds:
        monopoly.speed = round(speed, 2)
        print(f"\n{monopoly.speed}")
        monopoly.reset()
        monopoly.solve()
        monopoly.update_outputs()

if __name__ == "__main__":
    main()
