# HemoMemo AI — Full-System Benchmark

Version 1.0.0 · Target: HemoMemo v5.3.0 local architecture.

## What it tests

- Local architecture module presence and NumPy runtime.
- The real model.memory.EpisodicStore using a disposable temporary directory.
- Authenticated GET /health and GET /v1/info.
- POST /v1/chat response availability, latency, and configurable keyword screening.
- Invalid API key rejection and L6 timestamp/nonce replay protection.
- Repeat-request stability.
- Machine/Python details and optional RAM metrics using psutil.
- JSON, Markdown, and HTML reports.

Keyword matching is only an automated screening signal. It does not prove factual correctness. Manually inspect answer previews.

## Requirements

- Python 3 supported by the repository.
- Run from a source checkout.
- NumPy installed for the architecture check.
- Local HemoMemo API running at 127.0.0.1:8790 for API/chat tests.
- Local key in data/hemomemo_api.json, or set HEMOMEMO_API_KEY.

No external AI provider, cloud endpoint, Ollama, or third-party model is used.

## Run in PowerShell

From the repository root:

~~~~powershell
py -3 benchmarks\run_benchmark.py
~~~~

If the local API is OFF, let the runner start it for the test:

~~~~powershell
py -3 benchmarks\run_benchmark.py --start-server
~~~~

Or start it manually in one terminal:

~~~~powershell
py -3 server\hemomemo_server.py start
~~~~

Then run the benchmark in another terminal:

~~~~powershell
py -3 benchmarks\run_benchmark.py
~~~~

If the key is stored elsewhere:

~~~~powershell
$env:HEMEMEMO_API_KEY = "your-local-hemo-key"
py -3 benchmarks\run_benchmark.py
~~~~

Optional RAM/process metrics:

~~~~powershell
py -3 -m pip install psutil
~~~~

Run local architecture and isolated-memory checks without API/chat:

~~~~powershell
py -3 benchmarks\run_benchmark.py --skip-chat
~~~~

Run five repeat requests:

~~~~powershell
py -3 benchmarks\run_benchmark.py --repeat 5
~~~~

## Output

Reports are written to benchmarks/results:

- JSON: machine-readable results and response previews.
- Markdown: portable summary.
- HTML: browser-readable report.

Exit code 0 means no test failed; exit code 2 means one or more tests failed. INFO means skipped, not passed.

## Score (100 points)

| Category | Weight |
|---|---:|
| API availability | 10 |
| Chat keyword screening | 30 |
| Episodic memory | 20 |
| Security checks | 15 |
| Repeat-request stability | 10 |
| Local architecture | 5 |
| Performance measurement | 10 |

The score is normalized over categories actually tested. Score coverage shows how much of the 100-point weighting was exercised. Do not compare runs with materially different coverage.

## Existing Windows executable checks

The repository installation guide documents three separate package checks. Run them from the extracted app folder and record each exit code:

~~~~powershell
.\Hemomemo-Ultra-People.exe --selftest-server
.\Hemomemo-Ultra-People.exe --selftest-ui
.\Hemomemo-Ultra-People.exe --selftest-video
~~~~

These are not launched automatically by this Python runner.

## Non-destructive behavior

- Episodic-memory tests use a temporary directory that is removed after the run.
- No signup, signin, key rotation, or account deletion endpoint is called.
- No writes are made to data/memory, data/corpus*, model/checkpoints, or account files.
- Model weights and training state are not edited.
- --start-server starts a child process and terminates that child when the benchmark exits.
- Test prompts go only to the configured local HemoMemo server.
