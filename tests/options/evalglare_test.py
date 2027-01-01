"""Test evalglare options."""
import pytest

from honeybee_radiance_command._exception import InvalidValueError
from honeybee_radiance_command.options.evalglare import EvalglareOptions


def test_output():
    options = EvalglareOptions()
    assert options.to_radiance() == ''
    options.C = 'l+'
    options.d = True
    options.q = 2
    options.t = (1, 2, 3)
    assert options.to_radiance() == '-C l+ -d -q 2 -t 1.0 2.0 3.0'


def test_invalid_assignment():
    options = EvalglareOptions()
    with pytest.raises(InvalidValueError):
        options.C = 'x'
    with pytest.raises(AssertionError):
        options.q = 3
    with pytest.raises(AssertionError):
        options.l = (1, 2)


@pytest.mark.parametrize('first, second', [
    (('g', 1), ('G', 2)),
    (('i', 100), ('I', (100, 2, 1))),
    (('l', (1, 2, 3)), ('L', (1, 2, 3, 4))),
    (('t', (1, 2, 3)), ('T', (1, 2, 3))),
    (('A', 'mask.hdr'), ('l', (1, 2, 3))),
])
def test_conflicting_options(first, second):
    options = EvalglareOptions()
    setattr(options, *first)
    with pytest.raises(ValueError, match='Both'):
        setattr(options, *second)
