import os

import numpy as np
import pandas as pd

from monopoly import Monopoly


monopoly = Monopoly("2025")
monopoly.setup()
monopoly.load()
monopoly.set_solution(8.0)
monopoly.draw()
monopoly.setup_server()
monopoly.run()
