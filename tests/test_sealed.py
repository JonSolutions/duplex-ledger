from pathlib import Path
import pytest
from checker import verify

CASES = Path('/tests/cases')
GOLDENS = Path('/tests/goldens')
NAMES = [f'case_{i:02d}' for i in range(20)]


@pytest.mark.parametrize('name', NAMES)
def test_duplex_recovery(name):
    verify(CASES / f'{name}.json', GOLDENS / f'{name}.json')
