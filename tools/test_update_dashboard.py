from __future__ import annotations

import unittest
import xml.etree.ElementTree as ET
from datetime import datetime, UTC
from unittest.mock import patch

from update_dashboard import (
    DashboardError,
    Metrics,
    collect_metrics,
    displayed_metrics,
    refresh_dashboard_reference,
    refresh_svg,
    render_axis,
    render_bars,
)

NOW = datetime(2026, 12, 30, 8, 40, tzinfo=UTC)
SVG = """<svg xmlns="http://www.w3.org/2000/svg">
  <desc id="desc">Old description</desc>
  <text id="snapshot-timestamp">old</text>
  <text id="public-commit-total">45</text>
  <text id="public-repository-summary">across 3 public repositories</text>
  <text id="activity-title">PUBLIC COMMIT ACTIVITY / ACTIVE MONTHS 2026</text>
  <!-- COMMIT_AXIS_START -->old axis<!-- COMMIT_AXIS_END -->
  <!-- COMMIT_ACTIVITY_START -->
  <g class="commit-month" data-month="3" data-count="2"></g>
  <g class="commit-month" data-month="10" data-count="7"></g>
  <g class="commit-month" data-month="12" data-count="36"></g>
  <!-- COMMIT_ACTIVITY_END -->
</svg>
"""


class DashboardRenderingTests(unittest.TestCase):
    def setUp(self) -> None:
        self.metrics = Metrics(45, 3, 2026, {3: 2, 10: 7, 12: 36})

    def test_current_metrics_do_not_churn_timestamp_or_create_commit(self) -> None:
        updated, changed = refresh_svg(SVG, self.metrics, NOW, pending_commit=True)

        self.assertFalse(changed)
        self.assertEqual(updated, SVG)

    def test_pending_commit_is_counted_exactly_once(self) -> None:
        api_metrics = Metrics(46, 3, 2026, {3: 2, 10: 7, 12: 37})
        updated, changed = refresh_svg(SVG, api_metrics, NOW, pending_commit=True)
        expected = Metrics(47, 3, 2026, {3: 2, 10: 7, 12: 38})

        self.assertTrue(changed)
        self.assertEqual(displayed_metrics(updated, 2026), expected)
        second_update, second_change = refresh_svg(updated, expected, NOW, pending_commit=True)
        self.assertFalse(second_change)
        self.assertEqual(second_update, updated)

    def test_local_render_can_disable_commit_offset(self) -> None:
        api_metrics = Metrics(46, 3, 2026, {3: 2, 10: 7, 12: 37})

        updated, changed = refresh_svg(SVG, api_metrics, NOW, pending_commit=False)

        self.assertTrue(changed)
        self.assertEqual(displayed_metrics(updated, 2026), api_metrics)
        self.assertIn("2026-12-30 / 08:40 UTC", updated)
        ET.fromstring(updated)

    def test_all_months_and_empty_year_render_valid_svg(self) -> None:
        all_months = {month: month for month in range(1, 13)}
        _, scale = render_axis(all_months)
        bars = render_bars(all_months, scale)
        empty = render_bars({}, 12)

        self.assertEqual(bars.count('class="commit-month"'), 12)
        self.assertEqual(empty.count('class="commit-month"'), 0)
        self.assertIn("No public commits", empty)
        ET.fromstring(f"<svg>{bars}{empty}</svg>")

    def test_missing_marker_fails_closed(self) -> None:
        with self.assertRaises(DashboardError):
            refresh_svg("<svg />", self.metrics, NOW, pending_commit=False)

    def test_dashboard_cache_key_is_refreshed(self) -> None:
        readme = "![Metrics](assets/dashboard.svg?v=20260101000000)"

        updated = refresh_dashboard_reference(readme, NOW)

        self.assertEqual(updated, "![Metrics](assets/dashboard.svg?v=20261230084000)")

    def test_missing_or_duplicate_cache_key_fails_closed(self) -> None:
        with self.assertRaises(DashboardError):
            refresh_dashboard_reference("![Metrics](assets/dashboard.svg)", NOW)
        with self.assertRaises(DashboardError):
            refresh_dashboard_reference(
                "assets/dashboard.svg?v=20260101000000 assets/dashboard.svg?v=20260101000001",
                NOW,
            )


class DashboardApiTests(unittest.TestCase):
    @patch("update_dashboard.paginated_list")
    def test_collect_metrics_uses_public_repositories_and_selected_year(self, paginated) -> None:
        repositories = [
            {"name": "public-one", "visibility": "public", "default_branch": "main"},
            {"name": "public-two", "visibility": "public", "default_branch": "trunk"},
            {"name": "private-one", "visibility": "private", "default_branch": "main"},
        ]
        commits_one = [
            {"commit": {"author": {"date": "2026-12-30T08:00:00Z"}}},
            {"commit": {"author": {"date": "2026-03-01T08:00:00Z"}}},
            {"commit": {"author": {"date": "2025-12-30T08:00:00Z"}}},
        ]
        commits_two = [{"commit": {"author": {"date": "2026-12-29T08:00:00Z"}}}]
        paginated.side_effect = [repositories, commits_one, commits_two]

        metrics = collect_metrics("0xNullResearch", 2026, None)

        self.assertEqual(metrics, Metrics(4, 2, 2026, {3: 1, 12: 2}))
        self.assertEqual(paginated.call_count, 3)


if __name__ == "__main__":
    unittest.main()
