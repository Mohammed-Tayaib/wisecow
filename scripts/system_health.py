#!/usr/bin/env python3
"""Linux health monitor: CPU, memory, disk and process count."""
import logging
import os
import shutil
import sys
import time

CPU_MAX, MEM_MAX, DISK_MAX, PROC_MAX = 80, 80, 80, 500

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(message)s",
    level=logging.INFO,
    handlers=[logging.StreamHandler(), logging.FileHandler("system_health.log")],
)


def cpu_times():
    with open("/proc/stat") as f:
        v = [int(x) for x in f.readline().split()[1:9]]
    return sum(v), v[3] + v[4]  # total, idle + iowait


def cpu_percent():
    t1, i1 = cpu_times()
    time.sleep(1)
    t2, i2 = cpu_times()
    return 100 * (1 - (i2 - i1) / max(t2 - t1, 1))


def mem_percent():
    with open("/proc/meminfo") as f:
        m = {line.split(":")[0]: int(line.split()[1]) for line in f}
    return 100 * (1 - m["MemAvailable"] / m["MemTotal"])


def check(name, value, limit, unit="%"):
    bad = value > limit
    log = logging.warning if bad else logging.info
    log("%s%s: %.1f%s (limit %s%s)", "ALERT " if bad else "", name, value, unit, limit, unit)
    return bad


def main():
    disk = shutil.disk_usage("/")
    results = [
        check("CPU", cpu_percent(), CPU_MAX),
        check("Memory", mem_percent(), MEM_MAX),
        check("Disk /", 100 * disk.used / (disk.used + disk.free), DISK_MAX),
        check("Processes", sum(p.isdigit() for p in os.listdir("/proc")), PROC_MAX, ""),
    ]
    sys.exit(1 if any(results) else 0)


if __name__ == "__main__":
    main()
