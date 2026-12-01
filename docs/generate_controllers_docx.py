"""Safe entry point for rebuilding the AutoLoc report from the saved Newman report.

This script does not call the API or modify database records.
"""
from build_verified_report import main

if __name__ == "__main__":
    main()
