"""Test dcglare options."""
import pytest

from honeybee_radiance_command._exception import InvalidValueError
from honeybee_radiance_command.options.dcglare import DcglareOptions


def test_view_and_schedule():
    options = DcglareOptions()
    assert options.to_radiance() == ''
    options.l = 0.4
    options.b = 1500
    options.vf = 'view.vf'
    options.vi = 'f'
    options.sf = 'occ.txt'
    options.ss = 8
    options.se = 17
    assert options.to_radiance() == (
        '-b 1500.0 -l 0.4 -se 17.0 -sf occ.txt -ss 8.0 -vf view.vf -vif'
    )


def test_view_vectors():
    options = DcglareOptions()
    options.vd = (1, 0, 0)
    options.vu = (0, 0, 1)
    assert options.to_radiance() == '-vd 1.0 0.0 0.0 -vu 0.0 0.0 1.0'
    with pytest.raises(AssertionError):
        options.vd = (1, 0)
    with pytest.raises(InvalidValueError):
        options.vi = 'x'


@pytest.mark.parametrize('name', ['ss', 'se'])
def test_schedule_without_glare_limit(name):
    with pytest.warns(UserWarning, match='-l is not'):
        setattr(DcglareOptions(), name, 8)
