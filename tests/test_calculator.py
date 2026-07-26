from __future__ import annotations

import pytest
from demo_target import divide


def test_divide() -> None:
    assert divide(9, 3) == 3


def test_zero_divisor_is_rejected() -> None:
    with pytest.raises(ValueError, match="must not be zero"):
        divide(1, 0)
