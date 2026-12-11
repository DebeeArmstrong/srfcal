"""
Screen reader friendly calendar script
Purpose:
Using the parameters of month and year, builds a date calendar text output with each day on a single line.
This makes it easy to read on a Braille display or with a screen reader.
The text can be redirected to stdout where a user can make notes for dates to remember on each nearly empty line.
Each accessible calendar text file is easy for a user to separately export to the user's preferred note-taking device.
Again, this makes it easy to read with speech or Braille because tracking columns in unnecessary.
Alternatively, the calendar can be presented with each weekday on one line with all dates corresponding to that weekday following it on the same line.
This gives seven lines or rows making the calendar fit on one screen.
There's a single line for each day of the week and  all dates corresponding to that day of the week are in the same row.
This is the same as a visual calendar, except rotated 90 degrees to the left. Here, it is called a sideways calendar.
It is also easy to read in Braille and speech which reads across a row.
Or, a typical visually-oriented Unix-style calendar with columns for each weekday and rows of their dates can also be displayed as text.
The parameters for the command line are month, year and display mode.
Month: expressed as a two,  three or four-letter abbreviation or an entire word.
Year: expressed as 4 digits.
Mode:
        -d: one day on each line, (the default)
        -w: seven lines, one for each weekday
        -s: standard unix style calendar with rows for weeks and columns for days.
If no command line parameters are given, the defaults are the current month, current year and -d, one day per line.
Invalid months and years fall back to the current month and year. Invalid options and extra positional arguments are reported by argparse.
This program is free for anyone to modify.
Last tested on Python 3.13.
Deborah Armstrong (beginning Python coder) [September, 2025]
"""

import argparse
import datetime
import calendar


def get_current_month():
    # Returns a string representing the digits corresponding to the current month.
    current_month_number = datetime.date.today().month
    return str(current_month_number)


def get_current_year():
    # Returns a string representing the current year as four digits.
    current_year_number = datetime.date.today().year
    return str(current_year_number)


"""
We have to return the values for current month and year as strings,
because other functions that need to process string representations for these values entered by users require strings.
Those functions convert from the input strings to integers if they are valid.
"""


def build_parser():
    parser = argparse.ArgumentParser(
        description="Print a screen reader friendly calendar.",
        epilog=(
            "Month may be a number, a 2-4 letter abbreviation, or a full name. "
            "Invalid months and years default to the current month and year."
        ),
    )
    parser.add_argument(
        "month",
        nargs="?",
        default=get_current_month(),
        help="month to display (default: current month)",
    )
    parser.add_argument(
        "year",
        nargs="?",
        default=get_current_year(),
        help="four-digit year to display (default: current year)",
    )

    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        "-d",
        dest="mode",
        action="store_const",
        const="-d",
        help="display one day per line (default)",
    )
    modes.add_argument(
        "-w",
        dest="mode",
        action="store_const",
        const="-w",
        help="display one line per weekday",
    )
    modes.add_argument(
        "-s",
        dest="mode",
        action="store_const",
        const="-s",
        help="display a standard Unix-style calendar",
    )
    parser.add_argument(
        "-help",
        "-?",
        action="help",
        help=argparse.SUPPRESS,
    )
    parser.set_defaults(mode="-d")
    return parser


def get_args(argv=None):
    args = build_parser().parse_args(argv)
    return args.month, args.year, args.mode


def get_month_number(month_input: str):
    """
        Accepts a string representing a month and returns its number (1-12).
        Handles full month names, three or two-letter abbreviations,
        and month numbers as strings (e.g.,s "6" or "06").
        If the input is not a valid month representation, it returns the number of
        the current month.

        Args:
            month_input (str): The string to convert.
        Returns:
    ;        int: The month number (1-12).
    """
    # Define a mapping from lowercase month names to their numbers.
    month_map = {
        "january": 1,
        "february": 2,
        "march": 3,
        "april": 4,
        "may": 5,
        "june": 6,
        "july": 7,
        "august": 8,
        "september": 9,
        "october": 10,
        "november": 11,
        "december": 12,
    }

    # Get the current month as a default fallback value.
    current_month_str = get_current_month()

    # Normalize the input string for case-insensitive matching.
    normalized_input = month_input.strip().lower()

    # --- Step 1: Handle numeric input ---
    # Check if the input is a digit and convert it to an integer.
    if normalized_input.isdigit():
        month_num = int(normalized_input)
        # Validate if the number is within a valid month range (1-12).
        if 1 <= month_num <= 12:
            return month_num
    # --- Step 2: Handle string input (full name or abbreviation) ---
    else:
        # Check for a direct match with a full month name.
        if normalized_input in month_map:
            return month_map[normalized_input]

        # Accept the documented 2-4 letter abbreviations.
        if 2 <= len(normalized_input) <= 4:
            for name, num in month_map.items():
                if name.startswith(normalized_input):
                    return num

    # --- Step 3: Return the current month number as a fallback ---
    # If no valid month was found, return the current month's number.
    print("invalid month, defaulting to the current month.")
    return int(current_month_str)


def get_year_number(year_str):
    # checks if the string passed is a valid 4-digit year, and if not returns the current year.
    try:
        # Attempt to convert the string to an integer
        year = int(year_str)
        # Check if the integer is a 4-digit year
        if 1000 <= year <= 9999:
            return year
    except ValueError:
        # If conversion fails, pass to return current year
        pass
    # Return the current year if the input is invalid
    print("invalid year, defaulting to the current year.")
    return int(get_current_year())


def print_calendar_long(month: int, year: int) -> None:
    """
    Prints a calendar for a specified month and year, formatted with one day per line.

    Args:
        month (int): The month as a number (1-12).
        year (int): The year as a four-digit number.
    """
    # Get the current date to use as a fallback if the input is invalid.
    today = datetime.date.today()

    # Validate the month and year. If out of range, use the current month and year.
    if not (1 <= month <= 12):

        print("Invalid month number provided. Using the current month instead.")
        month = today.month

    if not (1000 <= year <= 9999):
        print("Invalid year number provided. Using the current year instead.")
        year = today.year

    # Use a try/except block to handle potential invalid date errors
    # for edge cases like February 30th (though our validation should prevent this).
    try:
        # Get the number of days in the given month.
        num_days = calendar.monthrange(year, month)[1]
        # Print the heading with the full month name and year.
        # calendar.month_name is a list where index 1 corresponds to January, 2 to February, etc.
        print(f"{calendar.month_name[month]}, {year}")

        # Iterate through each day of the month.
        for day in range(1, num_days + 1):
            # Get the day of the week (0=Mon, 1=Tue, ..., 6=Sun).
            weekday_num = calendar.weekday(year, month, day)

            # Use the weekday number to get the correct abbreviation from calendar.day_abbr.
            weekday_abbr = calendar.day_abbr[weekday_num]

            # Print the formatted line for the day.
            print(f"{weekday_abbr}: {day}")

    except calendar.IllegalMonthError:
        print(f"Error: Month {month} is not a valid month.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def print_sideways_calendar(month, year):
    # Create a calendar object with Sunday as the first day of the week
    cal = calendar.Calendar(firstweekday=calendar.SUNDAY)

    # Retrieve the month's days as a matrix
    month_days = cal.monthdayscalendar(year, month)

    # Transpose the matrix to have days of the week as rows
    transposed = list(map(list, zip(*month_days)))

    # Define day names
    day_names = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]

    # Print the calendar
    print(f"{calendar.month_name[month]} {year}".center(20))
    print()
    for day_name, days in zip(day_names, transposed):
        # Filter out zeros which represent days outside the current month
        days = [str(day).rjust(2) if day != 0 else "  " for day in days]
        print(f"{day_name}: {' '.join(days)}")


def unix_style_cal(month, year):
    """
    Prints a calendar for the given month and year, similar to the Unix cal command.

    Params:
        month (int): The month (1-12).
        year (int): The year.
    """
    # Create a TextCalendar instance
    cal = calendar.TextCalendar(calendar.SUNDAY)

    # Print the calendar for the specified month and year
    print(cal.formatmonth(year, month))


def main(argv=None):
    month_str, year_str, mode = get_args(argv)
    month = get_month_number(month_str)
    year = get_year_number(year_str)

    if mode == "-d":
        print_calendar_long(month, year)
    elif mode == "-w":
        print_sideways_calendar(month, year)
    else:
        unix_style_cal(month, year)


if __name__ == "__main__":
    main()
