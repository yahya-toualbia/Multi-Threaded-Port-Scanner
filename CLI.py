import argparse
import math

MIN_THREADS = 1
MAX_THREADS = 1000
MAX_TIMEOUT = 60.0

def validate_threads(value:str) -> int:
    """Validate and parse the thread count within the allowed range."""
    try:
        threads = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"this is not an integer ,got{value}") from None
    if MIN_THREADS <= threads <= MAX_THREADS:
        return threads
    else:
        raise argparse.ArgumentTypeError(f"This input only accepts numbers between {MIN_THREADS} and {MAX_THREADS}.")

def validate_timeout(value:str) -> float:
    """Validate and parse the socket timeout as a finite positive number."""
    try:
        timeout = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"this is not a float ,got{value}") from None

    
    if not math.isfinite(timeout):
        raise argparse.ArgumentTypeError(f"'{value}' is not a finite number")
 
    if not 0 < timeout <= MAX_TIMEOUT:
        raise argparse.ArgumentTypeError(
            f"timeout must be greater than 0 and at most {MAX_TIMEOUT} seconds, got {timeout}")
    return timeout

def build_parser():
    """Build and return the argument parser for the port scanner CLI."""

    parser = argparse.ArgumentParser(description="Multi-threaded port scanner program")

    parser.add_argument("target",help="IP address or domain name to scan")

    parser.add_argument("-p","--ports",help="ports to scan: a single port (80), a list (22,80,443) "
            "or a range (1-1024), the default is %(default)s",default="80")
    
    parser.add_argument("-t","--threads",type=validate_threads,help=f"number of ports scanned at the same time "
            f"({MIN_THREADS}-{MAX_THREADS}), the default is %(default)s.",default=20)
    
    parser.add_argument("--timeout",type=validate_timeout,help=f"seconds to wait for a reply from one port, "
             f"greater than 0 and at most {MAX_TIMEOUT}, the default is %(default)s second.",default=1.0)

    parser.add_argument("-o","--output",help="save scan results to a JSON file (e.g., results.json)",default=None,)
    
    parser.add_argument("-v","--verbose",action="store_true",help="show more information while scanning.")
    return parser

def parse_arguments(args_list = None):
    """Parse command-line arguments and return the resulting namespace."""

    parser = build_parser()
    args : argparse.Namespace = parser.parse_args(args_list)
    return args

