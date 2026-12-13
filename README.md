# ci-github-actions-demo

A small Python project that demonstrates a GitHub Actions workflow for automated testing.

## Workflow

### Basic workflow

The `Basic` workflow in `.github/workflows/basic.yaml` runs whenever code is pushed to the `main` branch.

It uses a matrix to test the project on Python 3.7, 3.8, 3.9, and 3.10:

1. Checks out the repository.
2. Sets up the selected Python version.
3. Runs all `test_*.py` files with `unittest`.

The matrix uses `fail-fast: false`, so every Python version is tested even if one version fails.

### Scheduled workflow

The `Scheduled Running` workflow in `.github/workflows/scheduler.yaml` runs daily at midnight UTC (`0 0 * * *`). It checks out the repository and prints `Scheduled build completed successfully!` to confirm that the scheduled job completed.

## Tasks

- Run the tests locally:

  ```bash
  python -m unittest discover -s . -p "test_*.py"
  ```

- Add or update tests in `test_*.py` files.
- Push changes to `main` to trigger the automated test workflow.
