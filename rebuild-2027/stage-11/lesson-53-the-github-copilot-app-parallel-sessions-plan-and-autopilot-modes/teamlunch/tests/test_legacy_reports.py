"""Characterization tests pinning legacy_reports.py behavior before extending it."""

from teamlunch.legacy_reports import calc_rpt, fmt_r, top_sp


def test_calc_rpt_empty_input():
    assert calc_rpt([]) == (0, 0, 0, {})


def test_calc_rpt_skips_rows_with_missing_or_empty_items():
    rows = [
        {"d": "Mon", "p": "Ada", "it": []},
        {"d": "Mon", "p": "Ben"},
        {"d": "Tue", "p": "Ada", "it": [(2, 1000)], "n": 2},
    ]
    assert calc_rpt(rows) == (2000, 1, 0, {"Ada": 2000})


def test_calc_rpt_no_discount_below_five_people():
    rows = [{"d": "Mon", "p": "Ada", "it": [(2, 1250)], "n": 4}]
    # Subtotal is 2500 -> no discount -> counts as high-value (>= 2500)
    assert calc_rpt(rows) == (2500, 1, 1, {"Ada": 2500})


def test_calc_rpt_applies_10_percent_half_up_discount_at_five_people():
    # Subtotal = 2505 -> 10% half-up = (2505 * 10 + 50) // 100 = 251 -> net = 2254
    # Post-discount 2254 < 2500, so high-value count must be 0
    rows = [{"d": "Mon", "p": "Ada", "it": [(1, 2505)], "n": 5}]
    assert calc_rpt(rows) == (2254, 1, 0, {"Ada": 2254})


def test_calc_rpt_strips_person_whitespace_and_accumulates():
    rows = [
        {"d": "Mon", "p": "  Ada  ", "it": [(1, 1500)], "n": 1},
        {"d": "Tue", "p": "Ada", "it": [(1, 1200)], "n": 1},
        {"d": "Wed", "p": "Ben ", "it": [(3, 1000)], "n": 1},
    ]
    assert calc_rpt(rows) == (5700, 3, 1, {"Ada": 2700, "Ben": 3000})


def test_top_sp_empty_returns_none_and_zero():
    assert top_sp([]) == (None, 0)
    assert top_sp([{"p": "Ada", "it": []}]) == (None, 0)


def test_top_sp_picks_highest_and_keeps_first_on_tie():
    rows = [
        {"d": "Mon", "p": "Ada", "it": [(2, 1000)], "n": 1},
        {"d": "Tue", "p": "Ben", "it": [(2, 1000)], "n": 1},
    ]
    assert top_sp(rows) == ("Ada", 2000)


def test_fmt_r_empty_returns_no_orders():
    assert fmt_r([]) == "No orders."


def test_fmt_r_formats_four_line_report_with_discount():
    rows = [
        {"d": "Mon", "p": "Ada", "it": [(3, 1250), (2, 1250)], "n": 5},  # 6250 -> 5625
        {"d": "Tue", "p": "Ben", "it": [(2, 1100)], "n": 2},              # 2200
    ]
    expected = (
        "Orders: 2\n"
        "Total: $78.25\n"
        "High-value (>= $25.00): 1\n"
        "Top spender: Ada ($56.25)"
    )
    assert fmt_r(rows) == expected

# --- Weekly summary extension tests (Stage 3 Finale) ---

from teamlunch.legacy_reports import format_weekly_summary, weekly_summary


def test_weekly_summary_empty_input():
    assert weekly_summary([]) == {
        "order_count": 0,
        "total_cents": 0,
        "formatted_total": "$0.00",
        "by_day": {},
        "busiest_day": None,
    }


def test_weekly_summary_groups_by_day_with_team_discount():
    rows = [
        {"d": "Mon", "p": "Ada", "it": [(3, 1250), (2, 1250)], "n": 5},  # 6250 -> 5625
        {"d": "Mon", "p": "Ben", "it": [(1, 1000)], "n": 1},              # 1000 (Mon = 6625)
        {"d": "Tue", "p": "Chi", "it": [(2, 1500)], "n": 2},              # 3000 (Tue = 3000)
        {"d": "Wed", "p": "Ada", "it": []},                               # skipped
    ]
    result = weekly_summary(rows)
    assert result["order_count"] == 3
    assert result["total_cents"] == 9625
    assert result["formatted_total"] == "$96.25"
    assert result["by_day"] == {"Mon": 6625, "Tue": 3000}
    assert result["busiest_day"] == "Mon"


def test_weekly_summary_defaults_missing_day_to_unknown():
    rows = [{"p": "Ada", "it": [(1, 1200)], "n": 1}]
    result = weekly_summary(rows)
    assert result["by_day"] == {"Unknown": 1200}
    assert result["busiest_day"] == "Unknown"


def test_weekly_summary_busiest_day_keeps_first_on_tie():
    rows = [
        {"d": "Tue", "p": "Ada", "it": [(2, 1000)], "n": 1},
        {"d": "Thu", "p": "Ben", "it": [(2, 1000)], "n": 1},
    ]
    assert weekly_summary(rows)["busiest_day"] == "Tue"


def test_format_weekly_summary_empty():
    assert format_weekly_summary([]) == "No weekly orders."


def test_format_weekly_summary_renders_breakdown():
    rows = [
        {"d": "Mon", "p": "Ada", "it": [(3, 1250), (2, 1250)], "n": 5},  # 5625
        {"d": "Tue", "p": "Ben", "it": [(2, 1100)], "n": 2},              # 2200
    ]
    expected = (
        "Weekly Orders: 2\n"
        "Weekly Total: $78.25\n"
        "Busiest Day: Mon ($56.25)\n"
        "  - Mon: $56.25\n"
        "  - Tue: $22.00"
    )
    assert format_weekly_summary(rows) == expected


def test_weekly_summary_matches_calc_rpt_grand_total():
    rows = [
        {"d": "Mon", "p": "Ada", "it": [(1, 2505)], "n": 5},
        {"d": "Wed", "p": "Ben", "it": [(2, 1300)], "n": 3},
        {"d": "Fri", "p": "Chi", "it": [(4, 900)], "n": 6},
    ]
    legacy_tot, legacy_cnt, _, _ = calc_rpt(rows)
    wk = weekly_summary(rows)
    assert wk["total_cents"] == legacy_tot
    assert wk["order_count"] == legacy_cnt


# --- Top spenders feature tests (Stage 4, Lesson 16) ---

import pytest
from teamlunch.legacy_reports import top_spenders


def test_top_spenders_returns_ranked_list():
    rows = [
        {"d": "Mon", "p": "Ada", "it": [(1, 1500)], "n": 1},
        {"d": "Tue", "p": "Ben", "it": [(3, 1200)], "n": 1},
        {"d": "Wed", "p": "Chi", "it": [(2, 1100)], "n": 1},
    ]
    assert top_spenders(rows) == [("Ben", 3600), ("Chi", 2200), ("Ada", 1500)]


def test_top_spenders_respects_limit():
    rows = [
        {"d": "Mon", "p": "Ada", "it": [(1, 1500)], "n": 1},
        {"d": "Tue", "p": "Ben", "it": [(3, 1200)], "n": 1},
        {"d": "Wed", "p": "Chi", "it": [(2, 1100)], "n": 1},
    ]
    assert top_spenders(rows, limit=2) == [("Ben", 3600), ("Chi", 2200)]


def test_top_spenders_tie_breaks_by_first_seen():
    rows = [
        {"d": "Mon", "p": "Ada", "it": [(2, 1000)], "n": 1},
        {"d": "Tue", "p": "Ben", "it": [(2, 1000)], "n": 1},
    ]
    assert top_spenders(rows, limit=2) == [("Ada", 2000), ("Ben", 2000)]


def test_top_spenders_empty_and_skipped_rows():
    assert top_spenders([]) == []
    assert top_spenders([{"d": "Mon", "p": "Ada", "it": []}]) == []


def test_top_spenders_rejects_non_positive_limit():
    with pytest.raises(ValueError, match="limit"):
        top_spenders([], limit=0)
    with pytest.raises(ValueError, match="limit"):
        top_spenders([], limit=-2)
