# Screen Reader Friendly Calendar Script

This is a command-line python script to print a date calendar to standard output. Redirecting will of course save it to a file. It is not an appointment calendar, but if redirected to a file, that file can be used for easily taking notes regarding appointments.

Its purpose is to format calendars in a way easier for screen access users to read. A typical, Unix-style calendar, which this script can also produce, shows  weeks in columns. Screen readers read from left to right, top to bottom, plus most Braille displays can only display the current row until they are panned. Magnification may only display a portion of the screen, making it hard to find something in a particular collumn.

This script has three modes:

- `-d` displays each day on its own line, beginning with an abbreviation for the day of the week, followed by a number for the corresponding date. This format gives plenty of nearly empty lines to log appointments or other details regarding a particular day.
- `-w` displays seven rows, one for each day of the week. This "sideways" calendar has a single row for each day of the week, displaying all weeks corresponding to that day name. Therefore, it is easy to find, say the third Thursday or fourth Tuesday. It's also easy to read with a single-line Braille display.
- `-s` displays a typical Unix-style calendar where each day of the week is a column and the weeks are rows. Visually it is easier to read, but not with speech, Braille and often magnification.

Invalid months and years default to the current month and year. The display defaults to `-d`; unknown options and extra positional arguments are reported by argparse.

## Usage

Run the script with Python. A Windows .EXE file is also included in the archive. With no parameters, it prints a calendar for the current month and year using `-d` with one day per line. Use `-h` or `--help` to see all options.

The first optional positional parameter is the month, specified as an integer between 1 and 12, a month abbreviation such as "Jan" or "Sep", or the entire month name. Abbreviations can be between 2 and 4 characters. Case is irrelevant.

The second optional positional parameter is the year, expressed as 4 digits, such as "1967" or "2021". Two digits are invalid. Invalid months and years fall back to the current month and year.

Choose an optional display mode with `-d`, `-w`, or `-s`. For example:

```text
python srfcal.py May 2025 -w
```

This prints the calendar for May 2025 in the sideways format.

Only one display mode may be selected at a time. Unknown options and extra positional arguments are reported by the command-line parser.

## Notes

The default `-d`, with one date per line, is very useful for people with minimal computer skills who need to keep calendar notes in a text file. A helper can print a calendar for them each month. Piped through More, it gives even an advanced user a quick look at the month even with a Braille display that has only 14 cells.

`-w`, printing a sideways calendar, consumes only nine lines of screen space and the month and a blank line take up the first two lines. This makes it quick to locate the day on which a particular date falls. This is also an excellent format to read with a single-line Braille display, or emboss in Braille since it is quick to read across rows.

`-s` gives output similar to a typical printed date calendar and the Unix `cal` command.

## Possible Future improvements

- Create a graphical user interface to prompt for the month, year and mode.
- Allow appointments to be entered after initial output is displayed which can be added on to the existing output on the line with the corresponding date.

Last updated, Deborah Armstrong, December, 2026

