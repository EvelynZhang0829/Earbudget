"""
EarBudget - core noise dose calculator

Based on the NIOSH recommended exposure limit (REL):
- 85 dBA for 8 hours = 100% of your daily noise dose
- Every 3 dB increase cuts the safe time in half (3-dB exchange rate)

Educational tool only, not medical advice.
"""

REFERENCE_LEVEL = 85   # dBA: the level you can hear for 8 hours
REFERENCE_HOURS = 8    # hours allowed at 85 dBA
EXCHANGE_RATE = 3      # every +3 dB halves the safe time


def safe_hours(decibels):
    """How many hours you can safely listen at this decibel level."""
    # Each EXCHANGE_RATE dB above 85 halves the time:
    # safe time = 8 / 2^((dB - 85) / 3)
    return REFERENCE_HOURS / (2 ** ((decibels - REFERENCE_LEVEL) / EXCHANGE_RATE))


def dose_percent(decibels, hours):
    """What percent of your daily noise budget this activity uses."""
    return hours / safe_hours(decibels) * 100


def daily_dose(activities):
    """Add up the dose of every activity in a day.

    activities is a list of (name, decibels, hours).
    """
    total = 0
    for name, decibels, hours in activities:
        total += dose_percent(decibels, hours)
    return total


def format_time(hours):
    """Turn 1.5 into '1 h 30 min' so it is easier to read."""
    total_minutes = round(hours * 60)
    h, m = divmod(total_minutes, 60)
    if h == 0:
        return f"{m} min"
    if m == 0:
        return f"{h} h"
    return f"{h} h {m} min"


if __name__ == "__main__":
    # 1. Check the formula against the official NIOSH table
    print("Safe listening time (NIOSH):")
    for db in [85, 88, 91, 94, 97, 100]:
        print(f"  {db} dBA -> {format_time(safe_hours(db))}")

    # 2. An example school day
    my_day = [
        ("Headphones on the commute", 94, 1.0),
        ("School cafeteria",          85, 0.5),
        ("Headphones while studying", 85, 2.0),
    ]

    print("\nMy day:")
    for name, db, hours in my_day:
        print(f"  {name}: {db} dBA for {format_time(hours)}"
              f" -> {dose_percent(db, hours):.0f}%")

    total = daily_dose(my_day)
    print(f"\nTotal hearing budget used: {total:.0f}%")
    if total > 100:
        print("Warning: you went over your safe daily noise dose!")
    else:
        print(f"You still have {100 - total:.0f}% of your budget left.")
