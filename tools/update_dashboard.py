#!/usr/bin/env python3
"""Update the self-contained public dashboard from official GitHub API data."""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

API_ROOT = "https://api.github.com"
OWNER = "0xNullResearch"
DASHBOARD_PATH = Path(__file__).resolve().parent.parent / "assets" / "dashboard.svg"
README_PATH = Path(__file__).resolve().parent.parent / "README.md"
MONTHS = ("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC")
MAX_PAGES = 20
MAX_RETRIES = 3


class DashboardError(RuntimeError):
    """An API or SVG validation error safe to print without credentials."""


@dataclass(frozen=True)
class Metrics:
    total_commits: int
    repository_count: int
    year: int
    monthly: dict[int, int]


def request_json(path: str, token: str | None) -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "0xNull-Public-Dashboard/1.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    url = f"{API_ROOT}{path}"
    for attempt in range(MAX_RETRIES):
        try:
            with urlopen(Request(url, headers=headers), timeout=30) as response:
                return json.load(response)
        except HTTPError as exc:
            retryable = exc.code == 429 or 500 <= exc.code < 600
            if retryable and attempt + 1 < MAX_RETRIES:
                retry_after = exc.headers.get("Retry-After")
                delay = min(float(retry_after), 10.0) if retry_after else 2.0**attempt
                time.sleep(delay)
                continue
            raise DashboardError(f"GitHub API returned HTTP {exc.code} for {path.split('?')[0]}") from exc
        except (URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
            if attempt + 1 < MAX_RETRIES:
                time.sleep(2.0**attempt)
                continue
            raise DashboardError(f"GitHub API request failed for {path.split('?')[0]}") from exc
    raise DashboardError("GitHub API retry loop ended unexpectedly")


def paginated_list(path: str, token: str | None) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for page in range(1, MAX_PAGES + 1):
        separator = "&" if "?" in path else "?"
        payload = request_json(f"{path}{separator}{urlencode({'per_page': 100, 'page': page})}", token)
        if not isinstance(payload, list) or any(not isinstance(item, dict) for item in payload):
            raise DashboardError(f"Unexpected GitHub API list response for {path.split('?')[0]}")
        items.extend(payload)
        if len(payload) < 100:
            return items
    raise DashboardError(f"Pagination limit reached for {path.split('?')[0]}")


def collect_metrics(owner: str, year: int, token: str | None) -> Metrics:
    repositories = paginated_list(f"/users/{quote(owner)}/repos?type=owner", token)
    public_repositories = [repo for repo in repositories if repo.get("visibility") == "public"]
    total = 0
    monthly: dict[int, int] = {}
    for repository in public_repositories:
        name = repository.get("name")
        default_branch = repository.get("default_branch")
        if not isinstance(name, str) or not isinstance(default_branch, str):
            raise DashboardError("Repository metadata lacks a name or default branch")
        path = f"/repos/{quote(owner)}/{quote(name)}/commits?sha={quote(default_branch)}"
        commits = paginated_list(path, token)
        total += len(commits)
        for commit in commits:
            date_value = commit.get("commit", {}).get("author", {}).get("date")
            if not isinstance(date_value, str):
                raise DashboardError(f"Commit metadata lacks an author date in {name}")
            try:
                committed_at = datetime.fromisoformat(date_value.replace("Z", "+00:00"))
            except ValueError as exc:
                raise DashboardError(f"Invalid commit timestamp in {name}") from exc
            if committed_at.year == year:
                monthly[committed_at.month] = monthly.get(committed_at.month, 0) + 1
    return Metrics(total, len(public_repositories), year, monthly)


def replace_once(text: str, pattern: str, replacement: str, label: str) -> str:
    updated, count = re.subn(pattern, replacement, text, count=1, flags=re.DOTALL)
    if count != 1:
        raise DashboardError(f"SVG marker is missing or ambiguous: {label}")
    return updated


def displayed_metrics(svg: str, year: int) -> Metrics:
    total_match = re.search(r'<text id="public-commit-total"[^>]*>(\d+)</text>', svg)
    repository_match = re.search(r"across (\d+) public repositor", svg)
    if not total_match or not repository_match:
        raise DashboardError("SVG metric identifiers are missing")
    monthly = {
        int(month): int(count)
        for month, count in re.findall(r'data-month="(\d+)" data-count="(\d+)"', svg)
    }
    return Metrics(int(total_match.group(1)), int(repository_match.group(1)), year, monthly)


def format_number(value: float) -> str:
    return f"{value:.2f}".rstrip("0").rstrip(".")


def render_axis(monthly: dict[int, int]) -> tuple[str, int]:
    peak = max(monthly.values(), default=0)
    step = max(3, math.ceil(max(peak * 1.15, 1) / 4))
    scale_max = step * 4
    labels = []
    for index in range(5):
        value = step * index
        y = 470 - index * 35
        labels.append(f'    <text x="98" y="{y}">{value}</text>')
    return (
        '  <g class="mono" fill="#8b9bb5" font-size="13" text-anchor="end">\n'
        + "\n".join(labels)
        + "\n  </g>",
        scale_max,
    )


def render_bars(monthly: dict[int, int], scale_max: int) -> str:
    active_months = sorted(month for month, count in monthly.items() if count > 0)
    if not active_months:
        return (
            '  <text x="466" y="405" text-anchor="middle" class="sans" '
            'fill="#8b9bb5" font-size="17">No public commits recorded for this year.</text>'
        )
    slot = 640 / len(active_months)
    bar_width = min(92.0, max(24.0, slot * 0.44))
    groups = []
    for index, month in enumerate(active_months):
        count = monthly[month]
        center = 160 + slot * (index + 0.5)
        x = center - bar_width / 2
        height = max(6.0, 140 * count / scale_max)
        y = 465 - height
        label_y = max(320.0, y - 13)
        groups.append(
            f'  <g class="commit-month" data-month="{month}" data-count="{count}">\n'
            f'    <rect x="{format_number(x)}" y="{format_number(y)}" '
            f'width="{format_number(bar_width)}" height="{format_number(height)}" rx="4" fill="url(#bar)"/>\n'
            f'    <text x="{format_number(center)}" y="{format_number(label_y)}" '
            'class="mono" fill="#f2f6fc" font-size="20" font-weight="700" '
            f'text-anchor="middle">{count}</text>\n'
            f'    <text x="{format_number(center)}" y="493" class="mono" fill="#b4c1d4" '
            f'font-size="16" text-anchor="middle">{MONTHS[month - 1]}</text>\n'
            "  </g>"
        )
    return "\n".join(groups)


def refresh_svg(svg: str, metrics: Metrics, now: datetime, pending_commit: bool) -> tuple[str, bool]:
    current = displayed_metrics(svg, metrics.year)
    if current == metrics:
        return svg, False
    if pending_commit:
        adjusted_monthly = dict(metrics.monthly)
        adjusted_monthly[now.month] = adjusted_monthly.get(now.month, 0) + 1
        metrics = Metrics(metrics.total_commits + 1, metrics.repository_count, metrics.year, adjusted_monthly)
    timestamp = now.strftime("%Y-%m-%d / %H:%M UTC")
    description_time = now.strftime("%Y-%m-%d %H:%M UTC")
    repository_word = "repository" if metrics.repository_count == 1 else "repositories"
    axis, scale_max = render_axis(metrics.monthly)
    updated = replace_once(
        svg,
        r'(<desc id="desc">).*?(</desc>)',
        rf"\1Real public repository metrics, a public commit activity chart for {metrics.year}, and the defensive engineering workflow. Snapshot {description_time}.\2",
        "description",
    )
    updated = replace_once(
        updated,
        r'(<text id="snapshot-timestamp"[^>]*>).*?(</text>)',
        rf"\g<1>{timestamp}\g<2>",
        "timestamp",
    )
    updated = replace_once(
        updated,
        r'(<text id="public-commit-total"[^>]*>).*?(</text>)',
        rf"\g<1>{metrics.total_commits}\g<2>",
        "commit total",
    )
    updated = replace_once(
        updated,
        r'(<text id="public-repository-summary"[^>]*>).*?(</text>)',
        rf"\g<1>across {metrics.repository_count} public {repository_word}\g<2>",
        "repository summary",
    )
    updated = replace_once(
        updated,
        r'(<text id="activity-title"[^>]*>).*?(</text>)',
        rf"\g<1>PUBLIC COMMIT ACTIVITY / ACTIVE MONTHS {metrics.year}\g<2>",
        "activity title",
    )
    updated = replace_once(
        updated,
        r"<!-- COMMIT_AXIS_START -->.*?<!-- COMMIT_AXIS_END -->",
        f"<!-- COMMIT_AXIS_START -->\n{axis}\n  <!-- COMMIT_AXIS_END -->",
        "commit axis",
    )
    updated = replace_once(
        updated,
        r"<!-- COMMIT_ACTIVITY_START -->.*?<!-- COMMIT_ACTIVITY_END -->",
        f"<!-- COMMIT_ACTIVITY_START -->\n{render_bars(metrics.monthly, scale_max)}\n  <!-- COMMIT_ACTIVITY_END -->",
        "commit activity",
    )
    return updated, True


def refresh_dashboard_reference(readme: str, now: datetime) -> str:
    """Version the dashboard URL so GitHub's image cache cannot pin stale metrics."""
    cache_key = now.strftime("%Y%m%d%H%M%S")
    updated, count = re.subn(
        r"assets/dashboard\.svg\?v=\d{14}",
        f"assets/dashboard.svg?v={cache_key}",
        readme,
    )
    if count != 1:
        raise DashboardError("README dashboard cache key is missing or ambiguous")
    return updated


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dashboard", type=Path, default=DASHBOARD_PATH)
    parser.add_argument("--readme", type=Path, default=README_PATH)
    parser.add_argument("--year", type=int, default=datetime.now(timezone.utc).year)
    parser.add_argument("--no-commit-offset", action="store_true", help="Do not predict the workflow update commit")
    parser.add_argument("--check", action="store_true", help="Fail when metrics differ; never write the SVG")
    args = parser.parse_args(argv)
    try:
        metrics = collect_metrics(OWNER, args.year, os.environ.get("GITHUB_TOKEN"))
        svg = args.dashboard.read_text(encoding="utf-8")
        now = datetime.now(timezone.utc)
        updated, changed = refresh_svg(
            svg,
            metrics,
            now,
            pending_commit=not args.no_commit_offset and not args.check,
        )
        if args.check:
            if changed:
                print("Dashboard metrics are stale", file=sys.stderr)
                return 1
            print("Dashboard metrics are current")
            return 0
        if changed:
            readme = refresh_dashboard_reference(args.readme.read_text(encoding="utf-8"), now)
            args.dashboard.write_text(updated, encoding="utf-8")
            args.readme.write_text(readme, encoding="utf-8")
            print(f"Dashboard updated: {metrics.total_commits} API commits; pending commit offset={not args.no_commit_offset}")
        else:
            print("Dashboard already current; no commit required")
        return 0
    except (DashboardError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
