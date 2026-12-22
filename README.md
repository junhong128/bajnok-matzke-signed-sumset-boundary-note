# The Zero-Index Case in a Signed Sumset Conjecture

**JunHong Ong** · Preliminary mathematical note · [GitHub](https://github.com/junhong128)

For four points on a line in the plane over the field of eleven elements, the ordinary and signed triple-sum minima both equal **10**. The published parameter rule assigns index zero and predicts strict inequality.

This is a scope correction to the literal rule in [Bajnok, Conjecture 12](https://arxiv.org/pdf/1512.03038v2#page=8). The underlying minimum already follows from established bounds. The general argument is confined to the zero-index case.

[Read the argument](derivation.md) · [Verification program](check.py) · [Recorded output](check-output.txt)

## Reproduce the calculation

Run `python3 check.py` from this directory using Python 3.12 with assertions enabled. The program tests the finite examples. The general conclusions depend on the arguments in the note.

## Review status

AI agents developed the candidate and the checks. The follow-up analysis had access to the proposed argument. Independent human review and priority remain open.
