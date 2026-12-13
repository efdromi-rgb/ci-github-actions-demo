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

## Configure a self-hosted runner

To run the Basic workflow on a self-hosted Ubuntu 22.04 runner, change its `runs-on` value in `.github/workflows/basic.yaml`:

```yaml
runs-on: [self-hosted, linux, x64, ubuntu-22.04]
```

The runner must have the `self-hosted`, `linux`, `x64`, and `ubuntu-22.04` labels.

1. Open the repository on GitHub.
2. Go to **Settings → Actions → Runners**.
3. Select **New self-hosted runner**.
4. Choose **Linux** and **x64**.
5. Follow the commands shown by GitHub to download and configure the runner.
6. When configuring the runner, add the `ubuntu-22.04` label:

   ```bash
   ./config.sh --url https://github.com/<owner>/<repository> --token <registration-token> --labels ubuntu-22.04
   ```

   Replace `<owner>`, `<repository>`, and `<registration-token>` with the values shown by GitHub. Registration tokens are temporary and should never be committed to the repository.

7. Start the runner:

   ```bash
   ./run.sh
   ```

Keep the runner process running while jobs are queued. To run it as a service, use the service installation commands shown by GitHub.

