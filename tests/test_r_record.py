"""R is run on Nick's machine, not in CI. This test, which runs everywhere,
checks that the committed record of that run matches the numbers and the R
code being tested: a change to either needs a local `make check` first."""

import r_check


def test_r_record_is_current():
    assert r_check.record_problems() == []


def test_fingerprint_changes_with_a_number():
    a = r_check.numbers_fingerprint({"m0.n": "100"})
    b = r_check.numbers_fingerprint({"m0.n": "101"})
    assert a != b
