# Inspect a single world

Run `python3.15 examples/trace.py second` from the repository root. This replays stress seed 60000 and adds an `intervals` array. Each entry gives the tick, the two sentinel returns released at that tick, the observation digest through that tick and each policy's allocation to the first patch. A missing return appears as `null`.

Compare the top-level `seed`, `inputs` and `arms` with the first stress row in the [historical ledger](../evidence/second.json). Only the last interval has seen the entire episode. Its `inputs` digest matches the top-level value. The [interval API](../docs/api/second.md) explains how to check the earlier digests.

Use `python3.15 examples/trace.py primary` for the original single-decision example.
