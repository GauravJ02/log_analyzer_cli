import time
from functools import wraps
from typing import Callable, Any
import argparse
import sys
from datetime import datetime
from .parser import read_log_file
from .filters import filter_entries
from .report import format_report
from .exceptions import LogAnalyzerError, InvalidDateFormatError
import os

def timer(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"[timer] {func.__name__} completed in {elapsed:.4f}s")
        return result
    return wrapper

def pasrse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Analyze log files by level and date range")
    parser.add_argument("--file", required=True, help="Path to the log file (e.g. server.log)")
    parser.add_argument("--level", default="ALL", choices=["ALL","INFO","WARN","ERROR"], help="Filter by log level (default: ALL)")
    parser.add_argument("--from", dest="from_dt", default=None, help="Start datetime filter, format: YYYY-MM-DD HH:MM:SS")
    parser.add_argument("--format", dest="fmt", default="text", choices=["text","json"], help="Output format: text or json (default: text)")
    parser.add_argument("--to", dest="to_dt")
    return parser.parse_args()

def validate_args(args: argparse.Namespace) -> None:
    if os.path.isdir(args.file):
        raise LogAnalyzerError(f"{args.file!r} is a dictonary, not a file.")

    fmt = "%Y-%m-%d %H:%M:%S"
    if args.from_dt:
        try:
            args.from_dt = datetime.strptime(args.from_dt, fmt)
        except ValueError:
            raise InvalidDateFormatError(f"Invalid --from date: {args.from_dt!r}")
        if args.to_dt:
            try:
                args.to_dt = datetime.strptime(args.to_dt, fmt)
            except ValueError:
                raise InvalidDateFormatError(f"Invalid --to date: {args.to_dt!r}")
@timer
def main() ->None:
    args = pasrse_args()
    try:
        validate_args(args)
        entries = read_log_file(args.file)
        filtered = filter_entries(entries, args.level, args.from_dt, args.to_dt)
        report = format_report(filtered, args.fmt)
        print(report)
    except LogAnalyzerError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()