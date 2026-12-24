# Reproducing the preprint

The PDF is built from Erdos307.tex and author.tex with pdfLaTeX. Both files should be in the same directory. Run pdflatex twice. The software version, build timestamps and any platform-added provenance can change the PDF bytes. SHA256SUMS refers to the files in this directory.

The mathematical paper is self-contained apart from standard theorems. There is no need to run the 61-prime project to read or verify it. For finite regression checks run the following from the paper directory with a standard Python installation.

```sh
set -eu
for f in check_circular.py check_prefix.py check_reconstruction.py check_sparse.py
do
    echo "$f"
    python3 "$f"
done > tests-current.txt
diff -u tests.txt tests-current.txt
python3 verify_extra.py > extra-current.log
diff -u extra.log extra-current.log
```
