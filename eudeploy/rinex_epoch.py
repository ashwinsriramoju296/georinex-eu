"""GNSS Ledger EU RINEX epoch helpers (EU upgrade for georinex-eu, MIT upstream)."""
from datetime import datetime

GPS_EPOCH = datetime(1980, 1, 6)


def parse_epoch_line(line):
    """Parse a RINEX 3 epoch line: '> 2024 03 15 00 00  0.0000000  0 12'."""
    s = line.strip()
    if not s.startswith(">"):
        raise ValueError("not a RINEX epoch line")
    parts = s[1:].split()
    if len(parts) < 8:
        raise ValueError("epoch line needs 8 fields")
    year, month, day, hour, minute = (int(p) for p in parts[:5])
    second = float(parts[5])
    flag = int(parts[6])
    nsat = int(parts[7])
    if not (1 <= month <= 12 and 1 <= day <= 31 and 0 <= hour < 24 and 0 <= minute < 60 and 0 <= second < 61):
        raise ValueError("epoch field out of range")
    return {"year": year, "month": month, "day": day, "hour": hour,
            "minute": minute, "second": second, "flag": flag, "nsat": nsat,
            "dt": datetime(year, month, day, hour, minute, int(second))}


def gps_time(dt):
    """GPS (week, seconds_of_week) for a naive UTC datetime."""
    delta = dt - GPS_EPOCH
    total = delta.days * 86400 + delta.seconds
    week, sow = divmod(total, 604800)
    return week, float(sow) + dt.microsecond / 1e6


def seconds_of_week(dt):
    return gps_time(dt)[1]


def epoch_gaps(epochs, threshold_s=31.0):
    """Return (index, gap_seconds) for gaps larger than threshold between consecutive epochs."""
    gaps = []
    for i in range(1, len(epochs)):
        gap = (epochs[i] - epochs[i - 1]).total_seconds()
        if gap > threshold_s:
            gaps.append((i, gap))
    return gaps
