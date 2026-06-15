import argparse
import sys
from pathlib import Path
from ..ml.preprocess import load_dataset
from ..ml.train import train_models
from ..app.analyzer import parse_email

def load_email_file(path: str) -> str:
    email_path = Path(path)
    if not email_path.exists():
        raise FileNotFoundError(f"Email file not found: {path}")
    return email_path.read_text(encoding="utf-8", errors="replace")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="phishguard", description="PhishGuard AI email security CLI")
    subparsers = parser.add_subparsers(dest="command")

    scan_parser = subparsers.add_parser("scan", help="Scan an .eml email file")
    scan_parser.add_argument("email_file", help="Path to the .eml file")

    train_parser = subparsers.add_parser("train", help="Train models from a CSV dataset")
    train_parser.add_argument("dataset_csv", help="CSV dataset path")

    version_parser = subparsers.add_parser("version", help="Print version information")

    args = parser.parse_args(sys.argv[1:] if argv is None else argv)
    if args.command is None:
        parser.print_help()
        return

    if args.command == "scan":
        raw = load_email_file(args.email_file)
        parsed = parse_email(raw)
        print("Subject:", parsed["subject"])
        print("From:", parsed["from"])
        print("Email body preview:", parsed["body"][:200])
        print("Scan completed.")
    elif args.command == "train":
        dataset = load_dataset(args.dataset_csv)
        summary = train_models(dataset)
        print("Training complete")
        print(summary)
    elif args.command == "version":
        print("PhishGuard AI v1.0.0")
    else:
        parser.print_help()
