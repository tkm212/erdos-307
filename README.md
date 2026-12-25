# Math proofs

A collection of mathematical investigations, proof attempts, preprints and reproducible computational checks.

## Problems

| Problem | Status |
| --- | --- |
| [Erdős problem 307](erdos-307/) | Proposed counting bound; awaiting independent review. Existence remains open. |

| [Finite-rate Epileptor cascades](finite-rate-epileptor-cascades/) | Research draft; proposed reachability and containment theorems, awaiting independent review. |

## Python environment

Install [uv](https://docs.astral.sh/uv/), then run `uv sync --locked` from the repository root. The current checks require only the Python standard library.

To reproduce the Erdős 307 checks:

```sh
cd erdos-307/paper
set -eu
for f in check_circular.py check_prefix.py check_reconstruction.py check_sparse.py; do
    echo "$f"
    uv run --locked python "$f"
done > tests-current.txt
diff -u tests.txt tests-current.txt
uv run --locked python verify_extra.py > extra-current.log
diff -u extra.log extra-current.log
```

See the [original reproduction instructions](erdos-307/paper/Reproduce.md) for LaTeX and checksum details. LaTeX is a separate system dependency.

## Adding a problem

Create a top-level folder with a README describing the statement, status, references and reproduction steps. Keep manuscripts, code and results together. Clearly distinguish conjectures, proposed proofs, finite checks and independently verified results. Add Python dependencies at the root only when needed; commit the updated lockfile. Finite checks are not formal proofs.
