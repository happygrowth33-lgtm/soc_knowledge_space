"""Short utilization sample, not a whole-run average. Only aggregate CPU counters."""
import csv, datetime, pathlib, sys, time
def sample():
    counters=list(map(int,pathlib.Path("/proc/stat").read_text().splitlines()[0].split()[1:9]))
    return sum(counters),sum(counters[3:5])
writer=csv.writer(sys.stdout,lineterminator="\n")
writer.writerow(["utc","elapsed_s","busy_ticks","total_ticks"])
t0=time.monotonic()
previous, idle=sample()
for i in range(30):
    time.sleep(1)
    current, now=sample()
    writer.writerow([datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                     round(time.monotonic()-t0,3),current-previous-(now-idle),current-previous])
    previous,idle=current,now
