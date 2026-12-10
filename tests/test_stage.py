from gen.stage import weeks_to_grid, render_svg

SAMPLE = {"data": {"user": {"contributionsCollection": {"contributionCalendar": {
  "totalContributions": 3,
  "weeks": [
    {"contributionDays": [{"contributionCount": 0, "date": "2026-01-04", "weekday": 0},
                          {"contributionCount": 2, "date": "2026-01-05", "weekday": 1}]},
    {"contributionDays": [{"contributionCount": 1, "date": "2026-01-11", "weekday": 0}]}]}}}}}


def test_grid_levels():
    assert weeks_to_grid(SAMPLE) == [(0, 0, 0), (0, 1, 2), (1, 0, 1)]


def test_svg_has_player_and_targets():
    svg = render_svg(weeks_to_grid(SAMPLE), total=3)
    assert svg.startswith("<svg")
    assert svg.count('class="shot"') == 2
    assert svg.count('class="blk"') == 2
    assert "3 contributions" in svg
