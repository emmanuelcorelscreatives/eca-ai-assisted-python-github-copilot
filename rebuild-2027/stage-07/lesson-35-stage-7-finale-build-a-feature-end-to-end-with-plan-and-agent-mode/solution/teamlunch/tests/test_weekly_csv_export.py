"""Tests for weekly order CSV export."""

from teamlunch.weekly_csv_export import export_weekly_orders_csv


def test_export_weekly_orders_csv_groups_days_in_first_seen_order():
    rows = [
        {"d": "Tue", "it": [(1, 2505)], "n": 5},
        {"d": "Mon", "it": [(2, 1000)]},
        {"d": "Tue", "it": [(1, 100)]},
    ]
    assert export_weekly_orders_csv(rows) == (
        "day,total_cents,formatted_total\n"
        "Tue,2354,$23.54\n"
        "Mon,2000,$20.00\n"
    )
    assert export_weekly_orders_csv(rows, include_total_row=True) == (
        "day,total_cents,formatted_total\n"
        "Tue,2354,$23.54\n"
        "Mon,2000,$20.00\n"
        "TOTAL,4354,$43.54\n"
    )


def test_export_weekly_orders_csv_empty_input():
    assert export_weekly_orders_csv([]) == "day,total_cents,formatted_total\n"
    assert export_weekly_orders_csv([], include_total_row=True) == (
        "day,total_cents,formatted_total\n"
    )


def test_export_weekly_orders_csv_skips_empty_and_missing_items():
    rows = [
        {"d": "Mon", "it": []},
        {"d": "Tue"},
        {"d": "Wed", "it": [(1, 500)]},
    ]
    assert export_weekly_orders_csv(rows) == (
        "day,total_cents,formatted_total\nWed,500,$5.00\n"
    )
    assert export_weekly_orders_csv(rows[:2]) == "day,total_cents,formatted_total\n"


def test_export_weekly_orders_csv_groups_missing_and_blank_days():
    rows = [
        {"it": [(1, 100)]},
        {"d": "  ", "it": [(1, 200)]},
        {"d": "Unknown", "it": [(1, 300)]},
        {"d": " Fri ", "it": [(1, 400)]},
    ]
    assert export_weekly_orders_csv(rows) == (
        "day,total_cents,formatted_total\n"
        "Unknown,600,$6.00\n"
        "Fri,400,$4.00\n"
    )


def test_export_weekly_orders_csv_quotes_special_day_labels():
    rows = [{"d": 'Day, "special"\nnext', "it": [(1, 100)]}]
    assert export_weekly_orders_csv(rows) == (
        'day,total_cents,formatted_total\n"Day, ""special""\nnext",100,$1.00\n'
    )
