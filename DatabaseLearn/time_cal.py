
#!/usr/bin/env python3
"""
Time Calculator for Lesson Planning
- Multiplies session counts by minutes/session
- Converts to minutes, hours+minutes, and decimal hours
- Compares two schedules
- Generates a reference table for common session lengths

"""

from typing import Tuple, List

def total_time(sessions: int, minutes_per_session: int) -> Tuple[int, int, int, float]:
    """
    Calculate total time for given sessions and minutes/session.

    Returns:
        total_minutes (int): total minutes
        hours (int): whole hours
        minutes (int): remaining minutes
        decimal_hours (float): hours in decimal form (e.g., 5.5 for 5h 30m)
    """
    total_minutes = sessions * minutes_per_session
    hours = total_minutes // 60
    minutes = total_minutes % 60
    decimal_hours = round(total_minutes / 60.0, 4)
    return total_minutes, hours, minutes, decimal_hours

def difference(a_minutes: int, b_minutes: int) -> Tuple[int, int, int, float]:
    """
    Difference between two totals in minutes (absolute).
    """
    diff = abs(a_minutes - b_minutes)
    hours = diff // 60
    minutes = diff % 60
    decimal_hours = round(diff / 60.0, 4)
    return diff, hours, minutes, decimal_hours

def print_result(label: str, sessions: int, mps: int):
    """
    Nicely formatted result for a single schedule.
    """
    total_minutes, hours, minutes, dec = total_time(sessions, mps)
    print(f"{label}: {sessions} × {mps} mins")
    print(f"  ➜ {total_minutes} minutes")
    print(f"  ➜ {hours} hours {minutes} minutes")
    print(f"  ➜ {dec} decimal hours")
    print()

def generate_reference_table(session_counts: List[int], lengths: List[int]):
    """
    Print a reference table of totals for given session counts and lengths.
    """
    print("\nReference Table (Totals):")
    print("-" * 64)
    # Header
    header = ["Sessions"] + [f"{m}m" for m in lengths]
    print("{:<10} ".format(header[0]) + " ".join(f"{h:<10}" for h in header[1:]))
    print("-" * 64)

    # Rows
    for s in session_counts:
        row = [str(s)]
        for m in lengths:
            mins, h, rem, _ = total_time(s, m)
            row.append(f"{h}h {rem}m")
        print("{:<10} ".format(row[0]) + " ".join(f"{cell:<10}" for cell in row[1:]))
    print("-" * 64)
    print("Tip: Use decimal hours for timetables or flex periods (e.g., 1.25h).")
    print()

def prompt_int(prompt_text: str, min_value: int = 1) -> int:
    """
    Prompt for an integer with basic validation.
    """
    while True:
        try:
            value = int(input(prompt_text).strip())
            if value < min_value:
                print(f"Please enter a number ≥ {min_value}.")
                continue
            return value
        except ValueError:
            print("Please enter a valid integer.")

def main():
    print("=== Time Calculator ===")
    print("Calculate totals and differences for session-based schedules.\n")

    # First schedule
    sessions_a = prompt_int("Enter number of sessions (A): ")
    mps_a = prompt_int("Enter minutes per session (A): ")

    # Second schedule
    sessions_b = prompt_int("Enter number of sessions (B): ")
    mps_b = prompt_int("Enter minutes per session (B): ")

    print()
    print_result("Schedule A", sessions_a, mps_a)
    print_result("Schedule B", sessions_b, mps_b)

    # Differences
    total_a, *_ = total_time(sessions_a, mps_a)
    total_b, *_ = total_time(sessions_b, mps_b)

    diff_mins, diff_h, diff_rem, diff_dec = difference(total_a, total_b)
    print("Difference between A and B:")
    print(f"  ➜ {diff_mins} minutes")
    print(f"  ➜ {diff_h} hours {diff_rem} minutes")
    print(f"  ➜ {diff_dec} decimal hours")
    print()

    # Reference table
    default_lengths = [15, 30, 45, 60, 75]
    # Build a reasonable range around the entered sessions
    max_sessions = max(sessions_a, sessions_b)
    session_range = list(range(1, max(max_sessions, 10) + 1))  # at least up to 10
    generate_reference_table(session_range, default_lengths)

    # Optional: quick examples for lesson demos
    print("Examples:")
    print_result("Example: 11 × 75 mins", 11, 75)
    print_result("Example: 11 × 30 mins", 11, 30)

if __name__ == "__main__":
    main()
