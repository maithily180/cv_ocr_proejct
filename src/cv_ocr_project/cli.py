from __future__ import annotations

import argparse

from rich.console import Console

from .ocr import build_output, save_json


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="CVVision OCR - computer vision pipeline for CV and resume OCR")
    parser.add_argument("input", help="Path to a CV PDF or image file")
    parser.add_argument("--output", default="cv_result.json", help="Output JSON file")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    console = Console()
    console.print(f"[bold green]Processing[/bold green] {args.input}...")

    payload = build_output(args.input)
    output_path = save_json(args.output, payload)

    console.print(f"[bold]Saved result:[/bold] {output_path}")
    console.print(f"[cyan]Email:[/cyan] {payload['profile']['email'] or 'n/a'}")
    console.print(f"[cyan]Skills:[/cyan] {', '.join(payload['profile']['skills']) if payload['profile']['skills'] else 'n/a'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
