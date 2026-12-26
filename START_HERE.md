# Start here

This is the complete local project bundle.

## On Windows

1. Install Python 3.10 or newer if it is not already installed.
2. Double-click `RUN_DEMO_WINDOWS.bat` to scan the included seven fixtures and create JSON/CSV reports under `reports/`.
3. Double-click `RUN_TESTS_WINDOWS.bat` to run the automated tests.

## Publish to your GitHub account

The project includes `PUBLISH_TO_GITHUB_WINDOWS.bat`. It uses Git and the GitHub CLI (`gh`) to create a **private** repository named `html-context-integrity-lab` and push the project. GitHub CLI must be installed and signed in first (`gh auth login`). The script stores no access token in the project.

The connected GitHub service in this workspace can write into existing repositories but cannot create a new repository, so publication itself cannot be completed from this session. The included script performs that final step from your computer.

## Documentation

- `README.md` — full English guide.
- `README_AR.md` — Arabic guide.
- `docs/` — methodology, test protocol, 0DIN policy notes, abstract/report templates, and conversion decisions.
