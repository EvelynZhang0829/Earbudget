"""
EarBudget - track your daily noise exposure like a battery bar

Based on the NIOSH recommended exposure limit (REL):
- 85 dBA for 8 hours = 100% of your daily noise dose
- Every 3 dB increase cuts the safe time in half (3-dB exchange rate)

Educational tool only, not medical advice.
"""

REFERENCE_LEVEL = 85   # dBA: the level you can hear for 8 hours
REFERENCE_HOURS = 8    # hours allowed at 85 dBA
EXCHANGE_RATE = 3      # every +3 dB halves the safe time

# Typical sound levels (dBA). Real levels vary with distance and volume.
# Sources: CDC, NIDCD, ASHA, NYC Department of Health
PRESETS = [
    ("Library",                   40),   # CDC Healthy Schools
    ("Normal conversation",       60),   # NIDCD / ASHA
    ("Busy traffic",              70),   # ASHA
    ("School cafeteria",          85),   # NYC Dept. of Health
    ("Subway",                    90),   # ASHA / NYC Dept. of Health
    ("Headphones (loud)",        100),   # ASHA: listening with earphones
    ("Concert",                  110),   # NIDCD
    ("Headphones (max volume)",  110),   # ASHA: max of some audio players
]


def safe_hours(decibels):
    """How many hours you can safely listen at this decibel level."""
    # Each EXCHANGE_RATE dB above 85 halves the time:
    # safe time = 8 / 2^((dB - 85) / 3)
    return REFERENCE_HOURS / (2 ** ((decibels - REFERENCE_LEVEL) / EXCHANGE_RATE))


def dose_percent(decibels, hours):
    """What percent of your daily noise budget this activity uses."""
    return hours / safe_hours(decibels) * 100


def daily_dose(activities):
    """Add up the dose of every activity. activities = list of (name, dB, hours)."""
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


def safe_time_text(decibels):
    """Readable safe time. Quiet sounds are safe for a whole day or more."""
    hours = safe_hours(decibels)
    if hours >= 24:
        return "safe all day"
    return "safe for " + format_time(hours)


def budget_bar(percent, width=20):
    """Draw a battery bar that shows how much budget is LEFT."""
    left = max(0, 100 - percent)
    filled = round(left / 100 * width)
    return "[" + "█" * filled + "░" * (width - filled) + f"] {left:.0f}% left"


def ask_number(prompt):
    """Keep asking until the user types a positive number."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
            if value > 0:
                return value
        except ValueError:
            pass
        print("  Please type a number bigger than 0.")


def choose_sound():
    """Show the menu. Returns (name, dB), or None when the user is done."""
    print("\nWhat did you listen to?")
    for i, (name, db) in enumerate(PRESETS, start=1):
        print(f"  {i}. {name} ({db} dBA, {safe_time_text(db)})")
    print("  c. Custom decibel level")
    print("  d. Done")

    while True:
        choice = input("Choose: ").strip().lower()
        if choice == "d":
            return None
        if choice == "c":
            name = input("  Name of the sound: ").strip() or "Custom sound"
            db = ask_number("  Decibel level (dBA): ")
            return (name, db)
        if choice.isdigit() and 1 <= int(choice) <= len(PRESETS):
            return PRESETS[int(choice) - 1]
        print("  Please choose a number from the list, c, or d.")


def main():
    print("=== EarBudget: your daily hearing budget ===")
    activities = []

    while True:
        sound = choose_sound()
        if sound is None:
            break
        name, db = sound
        minutes = ask_number(f"  How many minutes of {name}? ")
        hours = minutes / 60
        activities.append((name, db, hours))

        used = dose_percent(db, hours)
        total = daily_dose(activities)
        print(f"  -> This used {used:.0f}% of your budget.")
        print("  " + budget_bar(total))

    if not activities:
        print("No activities logged. See you next time!")
        return

    print("\n=== Today's summary ===")
    for name, db, hours in activities:
        print(f"  {name}: {db:g} dBA for {format_time(hours)}"
              f" -> {dose_percent(db, hours):.0f}%")

    total = daily_dose(activities)
    print(f"\nTotal budget used: {total:.0f}%")
    print(budget_bar(total))
    if total > 100:
        print("Warning: you went over your safe daily noise dose.")
        print("Tip: turn the volume down, take quiet breaks, or use earplugs.")


if __name__ == "__main__":
    main()
