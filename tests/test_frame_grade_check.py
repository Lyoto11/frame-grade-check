from frame_grade_check import analyze_pixels, verdict


def test_neutral_pixels_have_no_strong_cast():
    result = analyze_pixels([(100, 100, 100), (120, 120, 120)])
    assert result["green_minus_red"] == 0
    assert result["verdict"] == "no strong cast detected"


def test_green_cast_is_detected():
    result = analyze_pixels([(80, 120, 90), (90, 130, 95)])
    assert result["verdict"] == "green cast likely"


def test_warm_cast_is_detected():
    assert verdict(-20, -25) == "warm cast likely"
