"""Create and configure the virtual environment for the Industry Project.

Run from Command Prompt, PowerShell, Git Bash, or a terminal:
    python setup_venv.py

The script creates .venv beside this file, installs requirements.txt,
verifies the main imports, and registers a Jupyter kernel.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import subprocess
import sys
import venv


MIN_PYTHON = (3, 10)
MAX_PYTHON_EXCLUSIVE = (3, 15)
KERNEL_NAME = "industry-project-financial-nlp"
KERNEL_DISPLAY_NAME = "Python (Industry Project - Financial NLP)"


def run(command: list[str], description: str) -> None:
    """Run a command and stop with a clear message if it fails."""
    print(f"\n--- {description} ---")
    subprocess.run(command, check=True)


def venv_python(venv_dir: Path) -> Path:
    if os.name == "nt":
        return venv_dir / "Scripts" / "python.exe"
    return venv_dir / "bin" / "python"


def validate_python() -> None:
    version = sys.version_info[:2]
    if not (MIN_PYTHON <= version < MAX_PYTHON_EXCLUSIVE):
        raise SystemExit(
            "This project requires Python 3.10-3.14. "
            "Python 3.11 or 3.12 is recommended for the smoothest setup. "
            f"Current interpreter: {sys.version.split()[0]}"
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create the Financial NLP Industry Project virtual environment."
    )
    parser.add_argument(
        "--venv-name",
        default=".venv",
        help="Virtual-environment folder name (default: .venv).",
    )
    parser.add_argument(
        "--skip-kernel",
        action="store_true",
        help="Do not register the environment as a Jupyter kernel.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    validate_python()

    setup_dir = Path(__file__).resolve().parent
    requirements_path = setup_dir / "requirements.txt"
    venv_dir = setup_dir / args.venv_name

    if not requirements_path.exists():
        raise SystemExit(f"requirements.txt was not found at: {requirements_path}")

    print("Financial NLP Industry Project environment setup")
    print(f"Setup folder: {setup_dir}")
    print(f"Python used: {sys.executable} ({sys.version.split()[0]})")
    print(f"Environment: {venv_dir}")

    if venv_dir.exists():
        print("\nThe virtual environment already exists; it will be updated.")
    else:
        print("\nCreating the virtual environment...")
        venv.EnvBuilder(with_pip=True).create(venv_dir)

    python_path = venv_python(venv_dir)
    if not python_path.exists():
        raise SystemExit(f"Virtual-environment Python was not created: {python_path}")

    run(
        [str(python_path), "-m", "pip", "install", "--upgrade", "pip", "setuptools", "wheel"],
        "Updating installation tools",
    )
    run(
        [str(python_path), "-m", "pip", "install", "-r", str(requirements_path)],
        "Installing project libraries (this can take several minutes)",
    )

    if not args.skip_kernel:
        run(
            [
                str(python_path),
                "-m",
                "ipykernel",
                "install",
                "--user",
                "--name",
                KERNEL_NAME,
                "--display-name",
                KERNEL_DISPLAY_NAME,
            ],
            "Registering the Jupyter kernel",
        )

    verification_code = (
        "import clearml, datasets, evaluate, matplotlib, numpy, pandas, scipy, "
        "seaborn, sklearn, statsmodels, torch, transformers, yfinance; "
        "print('Core imports passed'); "
        "print('PyTorch:', torch.__version__); "
        "print('Transformers:', transformers.__version__); "
        "print('CUDA available:', torch.cuda.is_available())"
    )
    run([str(python_path), "-c", verification_code], "Verifying the installation")

    if os.name == "nt":
        command_prompt = rf"{args.venv_name}\Scripts\activate.bat"
        powershell = rf"{args.venv_name}\Scripts\Activate.ps1"
        git_bash = f"source {args.venv_name}/Scripts/activate"
        print("\nSetup complete. Activate it using one of these commands:")
        print(f"  Command Prompt: {command_prompt}")
        print(f"  PowerShell:     {powershell}")
        print(f"  Git Bash:       {git_bash}")
    else:
        print(f"\nSetup complete. Activate it with: source {args.venv_name}/bin/activate")

    if not args.skip_kernel:
        print(f"In Jupyter or VS Code, select: {KERNEL_DISPLAY_NAME}")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        raise SystemExit(
            f"\nSetup stopped because a command failed with exit code {error.returncode}. "
            "Check the error immediately above, then run this script again."
        ) from error
