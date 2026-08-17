"""Mock fixtures must give distinct topics distinct evidence.

Discovery's same-story fold (`_fold_same_story_records`) treats two floor
survivors as one story when they share an identical top comment OR >= 2
evidence URLs, and drops the lower-velocity twin. That is correct for real
runs - the comment above `_mock_stream_results` states the invariant it
depends on: "real runs never hand two distinct stories byte-identical
evidence".

A mock source that emits the same excerpts and the same product URLs for every
topic breaks that invariant, so unrelated mock topics collapse into one and a
judged topic silently disappears from the pending report. The amazon lane did
exactly this (fixed 2026-08-17); these tests pin the invariant for every mock
source so the next one cannot regress it.
"""

from __future__ import annotations

import pathlib
import re
import sys

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "skills/last30days/scripts"))

from lib import pipeline, schema  # noqa: E402

URL_RE = re.compile(r"https?://[^\s\"']+")

TOPIC_A = "browser-using agents"
TOPIC_B = "renamed mock topic"


def _subquery(topic: str, source: str) -> schema.SubQuery:
    return schema.SubQuery(
        label="primary",
        search_query=topic,
        ranking_query=f"What are people saying about {topic}?",
        sources=[source],
    )


# Sources the mock payload table covers. Kept explicit so a newly added mock
# lane fails this list rather than silently skipping the invariant.
_MOCK_SOURCES = [
    "reddit", "x", "youtube", "hackernews", "tiktok", "instagram",
    "digg", "arxiv", "techmeme", "trustpilot", "amazon", "jobs",
    "grounding", "polymarket", "github", "dripstack",
]


def _evidence(source: str, topic: str) -> tuple[set[str], list[str]]:
    """(urls, comment excerpts) a mock source emits for one topic."""
    try:
        items, _ = pipeline._mock_stream_results(source, _subquery(topic, source))
    except Exception as exc:  # pragma: no cover - surfaces as a clear failure
        pytest.fail(f"mock source {source!r} raised: {exc}")
    urls: set[str] = set()
    excerpts: list[str] = []

    def walk(node):
        if isinstance(node, dict):
            for key, value in node.items():
                if key in {"url", "link", "permalink"} and isinstance(value, str):
                    urls.add(value)
                elif key == "excerpt" and isinstance(value, str):
                    excerpts.append(value)
                else:
                    walk(value)
        elif isinstance(node, list):
            for entry in node:
                walk(entry)
        elif isinstance(node, str):
            urls.update(URL_RE.findall(node))

    walk(items)
    return urls, excerpts


@pytest.mark.parametrize("source", _MOCK_SOURCES)
def test_mock_source_urls_are_topic_distinct(source):
    """Two topics must not share >= 2 evidence URLs from one mock source.

    Two shared URLs is exactly the threshold `_same_story` folds on, so a
    source at or above it makes every pair of mock topics look like duplicates.
    """
    a_urls, _ = _evidence(source, TOPIC_A)
    b_urls, _ = _evidence(source, TOPIC_B)
    if not a_urls and not b_urls:
        pytest.skip(f"mock source {source!r} emits no URLs")
    shared = a_urls & b_urls
    assert len(shared) < 2, (
        f"mock source {source!r} hands two distinct topics {len(shared)} identical "
        f"evidence URLs, at or above the same-story fold threshold: "
        f"{sorted(shared)[:4]}. Derive them from the topic slug."
    )


@pytest.mark.parametrize("source", _MOCK_SOURCES)
def test_mock_source_comments_are_topic_distinct(source):
    """No comment excerpt may be byte-identical across two topics.

    `_same_story` folds on an identical non-None top comment alone, so one
    shared excerpt is enough to collapse two unrelated mock topics.
    """
    _, a_ex = _evidence(source, TOPIC_A)
    _, b_ex = _evidence(source, TOPIC_B)
    if not a_ex and not b_ex:
        pytest.skip(f"mock source {source!r} emits no comment excerpts")
    shared = set(a_ex) & set(b_ex)
    assert not shared, (
        f"mock source {source!r} hands two distinct topics byte-identical comment "
        f"excerpts {sorted(shared)[:2]}; the same-story fold reads that as proof "
        f"they are one story. Name the topic in the excerpt."
    )
