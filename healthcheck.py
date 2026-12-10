"""System health report: OS, CPU count, disk space. Standard library only."""
import os
import platform
import shutil
from datetime import datetime


def disk_status(percent):
    if percent >= 90:
        return "CRITICAL - free up space now"
    if percent >= 75:
        return "WARNING - plan a cleanup"
    return "OK"


def report(path=None):
    path = path or os.path.expanduser("~")
    try:
        d = shutil.disk_usage(path)
    except OSError:
        d = shutil.disk_usage(os.getcwd())
    used = d.used / d.total * 100
    return "\n".join([
        f"Report time : {datetime.now():%Y-%m-%d %H:%M}",
        f"Computer    : {platform.node()}",
        f"OS          : {platform.system()} {platform.release()}",
        f"CPU cores   : {os.cpu_count()}",
        f"Disk used   : {used:.1f}% ({d.free / 1e9:.1f} GB free)",
        f"Disk status : {disk_status(used)}",
    ])


if __name__ == "__main__":
    text = report()
    print(text)
    with open("health_report.txt", "w") as f:
        f.write(text + "\n")
