from input_handler import InputMapper


def test_normalize_key_handles_shift():
    mapper = InputMapper(controller=None)
    assert mapper._normalize_key('Left Shift') == 'shift'
    assert mapper._normalize_key('SHIFT') == 'shift'
