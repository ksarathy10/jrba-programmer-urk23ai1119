# Vaigai Parcel Service

Run commands from this directory with Python 3.10 or newer.
Run the lookup benchmark with `python bench.py`.

## Booking and route commands

Run these examples from the repository root. No external libraries are needed for these commands.

| Command | What it does | Exit codes |
| --- | --- | --- |
| `python vps.py summary data/bookings.csv` | Show valid and rejected counts, charges and service totals. | 0 on success, including rejected rows. 1 on file error. |
| `python vps.py export data/bookings.csv out/report.json` | Create the output directory and write valid parcels, totals and rejection reasons to JSON. Replaces the destination file if it exists. | 0 on success. 1 on file error. |
| `python vps.py route Tiruchirappalli Madurai` | Show the shortest route using data/roads.csv. Supply `--roads FILE` to use another road map. | 0 for a route or disconnected towns. 1 for unknown towns or road file errors. |

Invalid command syntax returns 2. Errors go to standard error.
