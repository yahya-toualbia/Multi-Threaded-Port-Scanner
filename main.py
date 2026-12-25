from scaner import PortScanner
from CLI import parse_arguments
import json
from pathlib import Path

parser = parse_arguments()
def parse_number_spec(parseinput:str):
    """Parse a port specification string of single ports, lists, and ranges into integers."""
    result = []
    for item in parseinput.strip().split(","):
        part = item.strip()
        if not part:
            continue
        
        if "-" in part:
            start_s, end_s = part.split("-", maxsplit=1)
            start_n, end_n = int(start_s), int(end_s)
            result.extend(range(start_n, end_n + 1))
        else:
            result.append(int(part))
    return result

def resolve_output_path(output_arg: str):
    """Normalize an output path and ensure it ends with a .json extension."""
    path = Path(output_arg)
    if path.suffix.lower() != ".json":
        path = path.with_name(f"{path.name}.json")
    return path


def save_json(output_arg: str, target: str, data: list[dict]):
    """Create parent directories if needed and write scan results to a JSON file."""
    out_path = resolve_output_path(output_arg)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "target": target,
        "results": data,
    }
    with out_path.open("w", encoding="utf-8") as file:
        json.dump(payload, file, indent=4)



scanner = PortScanner(parser.target,parse_number_spec(parser.ports))

if len(scanner.ports) == 1:
        scanner.scan_single_port(scanner.ports[0], parser.timeout)
        results = scanner.results
else:
        results = scanner.multi_threads(parser.threads, parser.timeout)

if parser.output:
        save_json(parser.output, parser.target, results)