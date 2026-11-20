# OGN Frequency Offset Monitor

Monitor an aircraft's frequency offset from the OGN APRS stream and report
measurements by receiving station.

## Requirements

- Python 3.9 or newer
- Network access to `aprs.glidernet.org:14580`

The script uses only Python's standard library.

## Usage

```bash
python3 ogn_frequency_offset_monitor.py DDA9A6
```

The positional argument is a six-character aircraft HEX identifier. The
monitor waits up to 60 seconds for each measurement by default; customize the
timeout with:

```bash
python3 ogn_frequency_offset_monitor.py DDA9A6 --timeout 120
```

Press `Ctrl+C` to stop monitoring and print a summary of the measurements
received so far.

## License

No license has been specified yet.
