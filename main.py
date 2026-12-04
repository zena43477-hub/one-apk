import sys, os, types
try:
    import numpy
except ImportError:
    sys.modules["numpy"] = types.ModuleType("numpy")

import pgzero.runner

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)
sys.argv = ["pgzrun", os.path.join(here, "game.py")]
pgzero.runner.main()
