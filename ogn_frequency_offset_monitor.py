#!/usr/bin/env python3
"""Monitor an aircraft's frequency offset using the OGN APRS stream."""

from __future__ import annotations

import argparse
import re
import socket
import sys
import time
from collections.abc import Iterator


SERVER = "aprs.glidernet.org"
PORT = 14580
LOGIN = "user anon pass -1 filter g/ALL r/50.0/10.0/500\r\n"


def hex_identifier(value: str) -> str:
    """Validate and normalize a six-character aircraft HEX identifier."""
    value = value.strip().upper()
    if not re.fullmatch(r"[0-9A-F]{6}", value):
        raise argparse.ArgumentTypeError(
            "The HEX identifier must contain exactly six hexadecimal characters."
        )
    return value


def frequency_offsets(
    identifier: str, timeout: float
) -> Iterator[tuple[str, float]]:
    """Yield receiving-station names and frequency offsets in kHz."""
    khz_pattern = re.compile(r"(?<![\w.])([+-]?\d+(?:\.\d+)?)\s*kHz\b", re.I)
    station_pattern = re.compile(r",qAS,([^,:\s]+)", re.I)
    deadline = time.monotonic() + timeout

    with socket.create_connection((SERVER, PORT), timeout=min(timeout, 10.0)) as sock:
        sock.sendall(LOGIN.encode("ascii"))
        stream = sock.makefile("r", encoding="ascii", errors="replace", newline="")

        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError
            sock.settimeout(remaining)

            try:
                line = stream.readline()
            except (TimeoutError, socket.timeout) as exc:
                raise TimeoutError from exc

            if not line:
                raise ConnectionError("The APRS server closed the connection.")
            if identifier not in line.upper():
                continue

            khz_match = khz_pattern.search(line)
            station_match = station_pattern.search(line)
            if khz_match and station_match:
                yield station_match.group(1).upper(), float(khz_match.group(1))
                deadline = time.monotonic() + timeout


def print_station_summary(
    station_statistics: dict[str, tuple[int, float]],
    overall_mean: float,
    sample_count: int,
) -> None:
    """Print each station's mean offset and its difference from the overall mean."""
    if not station_statistics:
        return

    print("\nStation summary")
    header = (
        f"{'Station':<12} | {'Samples':>7} | "
        f"{'Station mean':>14} | {'Difference':>14}"
    )
    print(header)
    print("-" * len(header))

    for station in sorted(station_statistics):
        count, station_mean = station_statistics[station]
        difference = station_mean - overall_mean
        print(
            f"{station:<12} | {count:7d} | "
            f"{station_mean:+10.3f} kHz | {difference:+10.3f} kHz"
        )

    print(
        "\nDifference = station mean - overall mean | "
        f"Final mean from {sample_count} measurements: {overall_mean:+.3f} kHz"
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Continuously monitor the frequency offset of an OGN aircraft "
            "HEX identifier."
        )
    )
    parser.add_argument("hex", type=hex_identifier, help="for example: DDA9A6")
    parser.add_argument(
        "--timeout",
        type=float,
        default=60.0,
        help="maximum wait for the next measurement in seconds (default: 60)",
    )
    args = parser.parse_args()

    if args.timeout <= 0:
        parser.error("--timeout must be greater than zero")

    sample_count = 0
    mean_offset = 0.0
    station_statistics: dict[str, tuple[int, float]] = {}

    try:
        for station, station_offset in frequency_offsets(args.hex, args.timeout):
            sample_count += 1

            # Update the running mean without retaining all previous samples.
            mean_offset += (station_offset - mean_offset) / sample_count
            difference = station_offset - mean_offset

            station_count, station_mean = station_statistics.get(station, (0, 0.0))
            station_count += 1
            station_mean += (station_offset - station_mean) / station_count
            station_statistics[station] = station_count, station_mean

            if sample_count == 1:
                header = (
                    f"{'Sample':>7} | {'Station':<12} | "
                    f"{'Station offset':>14} | {'Mean offset':>14} | "
                    f"{'Difference':>14}"
                )
                print(header)
                print("-" * len(header))

            print(
                f"{sample_count:7d} | {station:<12} | "
                f"{station_offset:+10.3f} kHz | {mean_offset:+10.3f} kHz | "
                f"{difference:+10.3f} kHz",
                flush=True,
            )
    except KeyboardInterrupt:
        if sample_count:
            print_station_summary(station_statistics, mean_offset, sample_count)
        else:
            print("\nNo measurement received.", file=sys.stderr)
        return 0
    except TimeoutError:
        print(
            f"No new measurement for {args.hex} received within "
            f"{args.timeout:g} seconds.",
            file=sys.stderr,
        )
        if sample_count:
            print_station_summary(station_statistics, mean_offset, sample_count)
        return 2
    except (OSError, ConnectionError) as exc:
        print(f"Connection error: {exc}", file=sys.stderr)
        if sample_count:
            print_station_summary(station_statistics, mean_offset, sample_count)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
