# log-analyzer-cli

A command-line tool to filter and analyze log files.

## Installation

pip install -r requirements.txt

## Usage

python main.py --file server.log --level ERROR --format json

## Arguments

--file Path to log file (required)
--level Filter level: ALL, INFO, WARN, ERROR (default: ALL)
--from Start datetime: YYYY-MM-DD HH:MM:SS
--to End datetime: YYYY-MM-DD HH:MM:SS
--format Output format: text or json (default: text)

## Package Structure

log_analyzer/
parser.py — generator-based file reader
filters.py — level and date range filtering
report.py — text and JSON output formatting
exceptions.py — custom exception hierarchy
cli.py — argparse entry point
