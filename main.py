"""CLI entry point for the Recruiter-Finder pipeline."""

from __future__ import annotations

import argparse
import asyncio
import logging
import os
import sys
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv


def _setup_logging(log_dir: str = "logs") -> None:
    Path(log_dir).mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = Path(log_dir) / f"run_{timestamp}.log"

    fmt = "%(asctime)s %(levelname)-8s %(name)s — %(message)s"
    logging.basicConfig(
        level=logging.INFO,
        format=fmt,
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(log_file, encoding="utf-8"),
        ],
    )
    logging.getLogger("browser_use").setLevel(logging.WARNING)
    logging.getLogger("playwright").setLevel(logging.WARNING)
    logging.info("Logging to %s", log_file)


def main() -> None:
    load_dotenv()

    parser = argparse.ArgumentParser(
        description="Recruiter-Finder: AI-powered recruiter contact scraper"
    )
    parser.add_argument(
        "--input",
        default="docs/aitf様_企業名募集職種調査.xlsx",
        help="Path to input Excel file",
    )
    parser.add_argument(
        "--output",
        default="output/results.csv",
        help="Path to output CSV file",
    )
    parser.add_argument(
        "--concurrency",
        type=int,
        default=3,
        help="Number of companies to process in parallel (default: 3)",
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run browser in headless mode (default: visible)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Pre-search only — verify data loading and DuckDuckGo without launching browser",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Process only the first N companies (for testing)",
    )
    parser.add_argument(
        "--resume",
        action="store_true",
        help="Skip companies already present in the output CSV and append new results",
    )

    args = parser.parse_args()

    _setup_logging()
    logger = logging.getLogger(__name__)

    if not args.dry_run and not os.getenv("GOOGLE_API_KEY"):
        logger.error(
            "GOOGLE_API_KEY is not set. Copy .env.example to .env and add your key, "
            "or set the environment variable. Use --dry-run to skip the browser agent."
        )
        sys.exit(1)

    logger.info(
        "Starting Recruiter-Finder | input=%s | output=%s | concurrency=%d | "
        "headless=%s | dry_run=%s | limit=%s | resume=%s",
        args.input,
        args.output,
        args.concurrency,
        args.headless,
        args.dry_run,
        args.limit,
        args.resume,
    )

    from src.pipeline import run_pipeline

    asyncio.run(
        run_pipeline(
            xlsx_path=args.input,
            output_path=args.output,
            concurrency=args.concurrency,
            headless=args.headless,
            dry_run=args.dry_run,
            limit=args.limit,
            resume=args.resume,
        )
    )

    logger.info("Done. Results at: %s", args.output)


if __name__ == "__main__":
    main()
