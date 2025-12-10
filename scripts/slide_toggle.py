
#!/usr/bin/env python3

import subprocess
import time
import sys

BARS = ["izquierda", "centro", "derecha"]
HIDE_Y = -28
SHOW_Y = 0
STEP = 4
DELAY = 0.015

def polybar_running():
    return subproces.run(
      ["pgrep", "-x", "polybar"],
      studout=subprocess.DEVNULL
  ).returncode == 0

def kill_polybar():
    subproces.run(["killall", "-q", "polybar"])
    while polybar_running():
        time.sleep(0.05)

def launc(offset):
