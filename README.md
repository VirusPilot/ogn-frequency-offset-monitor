# OGN Frequency Offset Monitor

Monitor an aircraft's frequency offset from the OGN APRS stream and report
measurements by several receiving station. From that report each station's ppm
may be corrected accordingly but should be verified using similar methods.

The script collects frequency offset measurements between an aircraft's
transmitter and the stations receiving its signal. It calculates an ongoing
mean and displays how each station's measurement differs from that mean.

### Live measurements

| Sample | Station | Station offset | Mean offset | Difference |
| ---: | :--- | ---: | ---: | ---: |
| 1 | EDVP | -6.800 kHz | -6.800 kHz | +0.000 kHz |
| 2 | EDVP | -6.800 kHz | -6.800 kHz | +0.000 kHz |
| 3 | EDVQ | -12.100 kHz | -8.567 kHz | -3.533 kHz |
| 4 | BERHEIDE | -10.700 kHz | -9.100 kHz | -1.600 kHz |
| 5 | EDBM1 | -9.500 kHz | -9.180 kHz | -0.320 kHz |
| 6 | EDVP | -6.800 kHz | -8.783 kHz | +1.983 kHz |
| 7 | EDVP | -6.800 kHz | -8.500 kHz | +1.700 kHz |
| 8 | EDVQ | -12.100 kHz | -8.950 kHz | -3.150 kHz |
| 9 | EDVP | -6.800 kHz | -8.711 kHz | +1.911 kHz |
| 10 | EDVP | -6.800 kHz | -8.520 kHz | +1.720 kHz |
| 11 | EDVP | -6.800 kHz | -8.364 kHz | +1.564 kHz |
| 12 | EDVP | -6.800 kHz | -8.233 kHz | +1.433 kHz |
| 13 | EDVP | -6.800 kHz | -8.123 kHz | +1.323 kHz |
| 14 | EDBM1 | -9.500 kHz | -8.221 kHz | -1.279 kHz |
| 15 | EDVP | -6.900 kHz | -8.133 kHz | +1.233 kHz |
| 16 | EDVP | -6.900 kHz | -8.056 kHz | +1.156 kHz |
| 17 | EDVP | -8.000 kHz | -8.053 kHz | +0.053 kHz |
| 18 | EDVP | -8.100 kHz | -8.056 kHz | -0.044 kHz |
| 19 | EDVP | -8.100 kHz | -8.058 kHz | -0.042 kHz |
| 20 | EDVP | -8.100 kHz | -8.060 kHz | -0.040 kHz |
| 21 | EDVP | -8.200 kHz | -8.067 kHz | -0.133 kHz |
| 22 | EDBM1 | -9.500 kHz | -8.132 kHz | -1.368 kHz |
| 23 | EDVP | -8.100 kHz | -8.130 kHz | +0.030 kHz |
| 24 | EDVP | -7.000 kHz | -8.083 kHz | +1.083 kHz |
| 25 | EDVP | -8.100 kHz | -8.084 kHz | -0.016 kHz |
| 26 | EDVP | -8.200 kHz | -8.088 kHz | -0.112 kHz |
| 27 | EDVP | -7.000 kHz | -8.048 kHz | +1.048 kHz |
| 28 | EDVP | -8.300 kHz | -8.057 kHz | -0.243 kHz |
| 29 | EDVP | -7.000 kHz | -8.021 kHz | +1.021 kHz |
| 30 | EDVP | -8.300 kHz | -8.030 kHz | -0.270 kHz |
| 31 | EDVP | -8.200 kHz | -8.035 kHz | -0.165 kHz |
| 32 | EDVP | -8.500 kHz | -8.050 kHz | -0.450 kHz |
| 33 | EDBM1 | -8.300 kHz | -8.058 kHz | -0.242 kHz |

After exiting, a summary is provided like this:

### Station summary

| Station | Samples | Station mean | Difference |
| :--- | ---: | ---: | ---: |
| BERHEIDE | 1 | -10.700 kHz | -2.642 kHz |
| EDBM1 | 4 | -9.200 kHz | -1.142 kHz |
| EDVP | 26 | -7.469 kHz | +0.588 kHz |
| EDVQ | 2 | -12.100 kHz | -4.042 kHz |

Difference = station mean - overall mean | Final mean from 33 measurements: -8.058 kHz

This example summary suggests that station EDVQ's ppm might be -4 ppm off.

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
