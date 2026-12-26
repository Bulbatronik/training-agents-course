# /// script
# dependencies = ["trackio"]
# ///

import math

import trackio

trackio.init(project="training-agents-course", name="setup-check")
for step in range(50):
    trackio.log({"loss": 2.0 * math.exp(-step / 15) + 0.1})
trackio.finish()