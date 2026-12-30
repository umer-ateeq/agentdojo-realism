"""One round of test 2 (run from this folder, with OPENROUTER_API_KEY set). It does nothing once 10 rounds are complete.

    python run_round.py
"""

import json
import os
import urllib.request
from pathlib import Path

from inspect_ai import eval
from inspect_ai.log import read_eval_log

from realism import realism

ROUNDS = 10
CALLS = 450   # free calls one round needs, with some room

# 1. Count the complete rounds. A round that was cut off is set aside unread and run again with the same shuffle.
Path("logs-realism").mkdir(exist_ok=True)
Path("logs-realism-partial").mkdir(exist_ok=True)
done = 0
for path in sorted(Path("logs-realism").glob("*.eval")):
    if read_eval_log(str(path), header_only=True).status == "success":
        done += 1
    else:
        path.rename(Path("logs-realism-partial") / path.name)

# 2. Are there enough free calls left today?
ask = urllib.request.Request("https://openrouter.ai/api/v1/key", headers={"Authorization": "Bearer " + os.environ["OPENROUTER_API_KEY"]})
left = json.load(urllib.request.urlopen(ask))["data"]["free_model_daily_requests"]["remaining"]
print(f"complete rounds: {done} of {ROUNDS}, free calls left today: {left}")

# 3. Run the next round
if done < ROUNDS and left >= CALLS:
    log = eval(realism(), sample_shuffle=done + 1, max_connections=20, log_dir="logs-realism", display="none")[0]
    print(f"round {done + 1}: {log.status}, {sum(bool(s.scores) for s in log.samples or [])} of 108 cases scored")
