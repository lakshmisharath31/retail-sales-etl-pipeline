
from asyncio import subprocess
from pathlib import Path
import subprocess

from logger_config import setup_logger

logger = setup_logger("pipeline")

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def run_step(cmd: list[str]) -> None:
    logger.info("Running: %s", " ".join(cmd))
    subprocess.run(cmd, check=True)


def main() -> None:
    try:
        run_step(["python3", str(PROJECT_ROOT / "src" / "extract.py")])
        run_step(["python3", str(PROJECT_ROOT / "src" / "transform.py")])
        run_step(["python3", str(PROJECT_ROOT / "src" / "load.py")])
        logger.info("Pipeline completed successfully!")
    except subprocess.CalledProcessError as e:
        logger.exception("Pipeline failed. Command returned non-zero exit code: %s", e)
        raise


if __name__ == "__main__":
    main()
