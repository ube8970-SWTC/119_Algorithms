"""Part 1 test scaffold: suggested case counts; refer to the task contracts and practice."""

from copy import deepcopy
from task_a_badge_scans import duplicate_badges_scan, duplicate_badges_set
from task_b_service_routes import find_route, reconstruct_path
from task_c_support_ranking import rank_support
from assessment_data import SCANS, GRAPH, RESOURCES, PROFILE, WEIGHTS

TEST_TASK = "ALL"  # Select "A", "B", "C", or "ALL" for the work you are checking.


def test_a_empty_input():
    """Completed example: both approaches should report no duplicates."""
    records = []
    expected = []
    actual_scan = duplicate_badges_scan(records)
    actual_set = duplicate_badges_set(records)
    assert actual_scan == expected
    assert actual_set == expected


def test_a_reporting_and_preservation():
    """Check badge identity, first-repeat order and unchanged input."""
    scans_before = deepcopy(SCANS)
    expected_scans = ["R204", "R101", "R330"]
    assert duplicate_badges_scan(SCANS) == expected_scans
    assert duplicate_badges_set(SCANS) == expected_scans
    assert SCANS == scans_before

    records = [
        {"badge_id": "A", "name": "Same name"},
        {"badge_id": "B", "name": "Same name"},
        {"badge_id": "A", "name": "Changed name"},
        {"badge_id": "B", "name": "Same name"},
        {"badge_id": "A", "name": "Changed again"},
    ]
    records_before = deepcopy(records)
    expected = ["A", "B"]
    assert duplicate_badges_scan(records) == expected
    assert duplicate_badges_set(records) == expected
    assert records == records_before

    unique_records = [
        {"badge_id": "C", "name": "One"},
        {"badge_id": "D", "name": "One"},
    ]
    assert duplicate_badges_scan(unique_records) == []
    assert duplicate_badges_set(unique_records) == []


def test_b_routes_and_closures():
    """Check a normal route, a reroute and an unreachable goal."""
    assert find_route(GRAPH, "Welcome", "Pickup") == [
        "Welcome", "Reception", "Shortcut", "Pickup"
    ]
    assert find_route(GRAPH, "Welcome", "Pickup", ["Shortcut"]) == [
        "Welcome", "Reception", "Hall", "Storage", "Pickup"
    ]
    assert find_route(GRAPH, "Welcome", "Pickup", ["Shortcut", "Storage"]) is None
    assert find_route(GRAPH, "Welcome", "Annex") is None


def test_b_boundaries_and_preservation():
    """Check route boundaries and independent source preservation."""
    graph_before = deepcopy(GRAPH)
    blocked = ["Shortcut"]
    blocked_before = blocked.copy()
    parents = {"Welcome": None, "Reception": "Welcome", "Shortcut": "Reception"}
    parents_before = parents.copy()

    assert reconstruct_path(parents, "Shortcut") == [
        "Welcome", "Reception", "Shortcut"
    ]
    assert parents == parents_before
    assert find_route(GRAPH, "Welcome", "Welcome") == ["Welcome"]
    assert find_route(GRAPH, "Welcome", "Welcome", ["Welcome"]) is None
    assert find_route(GRAPH, "Welcome", "Pickup", ["Welcome"]) is None
    assert find_route(GRAPH, "Welcome", "Pickup", ["Pickup"]) is None
    assert find_route(GRAPH, "Welcome", "Pickup", blocked) == [
        "Welcome", "Reception", "Hall", "Storage", "Pickup"
    ]
    assert GRAPH == graph_before
    assert blocked == blocked_before


def test_c_rankings_and_scores():
    """Check late candidates, an independent denominator and the exact tie."""
    all_rows = rank_support(RESOURCES, PROFILE, WEIGHTS, len(RESOURCES))
    assert [row["id"] for row in all_rows] == [
        "H01", "H03", "H04", "H05", "H02", "H06"
    ]

    by_id = {row["id"]: row for row in all_rows}
    assert by_id["H04"]["matched"] == ["urgent"]
    assert by_id["H04"]["contributions"] == {"urgent": 3}
    assert by_id["H04"]["union_weight"] == 5
    assert by_id["H04"]["score"] == 3 / 5
    assert by_id["H05"]["matched"] == ["account", "urgent"]
    assert by_id["H05"]["contributions"] == {"account": 1, "urgent": 3}
    assert by_id["H05"]["union_weight"] == 8
    assert by_id["H05"]["score"] == 4 / 8

    tied_resources = [
        {"id": "H03", "title": "Third", "tags": ["account", "urgent"]},
        {"id": "H01", "title": "First", "tags": ["urgent", "account"]},
    ]
    assert [row["id"] for row in rank_support(
        tied_resources, PROFILE, WEIGHTS, 2
    )] == ["H01", "H03"]


def test_c_boundaries_and_preservation():
    """Check result limits, missing tags and unchanged source inputs."""
    resources_before = deepcopy(RESOURCES)
    profile_before = deepcopy(PROFILE)
    weights_before = deepcopy(WEIGHTS)
    assert rank_support(RESOURCES, PROFILE, WEIGHTS, 0) == []
    assert len(rank_support(RESOURCES, PROFILE, WEIGHTS, len(RESOURCES) + 5)) == len(RESOURCES)
    assert rank_support([], PROFILE, WEIGHTS, 2) == []
    assert RESOURCES == resources_before
    assert PROFILE == profile_before
    assert WEIGHTS == weights_before

    resources = [
        {"id": "DUP", "title": "Duplicate tags", "tags": ["account", "account", "urgent"]},
        {"id": "MISSING", "title": "Missing tags"},
        {"id": "NONE", "title": "None tags", "tags": None},
    ]
    resources_before = deepcopy(resources)
    rows = rank_support(
        resources, ["account", "account", "urgent"], WEIGHTS, 3
    )
    by_id = {row["id"]: row for row in rows}
    assert by_id["DUP"]["matched"] == ["account", "urgent"]
    assert by_id["DUP"]["union_weight"] == 4
    assert by_id["DUP"]["score"] == 1
    assert by_id["MISSING"]["matched"] == []
    assert by_id["MISSING"]["score"] == 0
    assert by_id["NONE"]["matched"] == []
    assert by_id["NONE"]["score"] == 0
    assert resources == resources_before

    zero_weight = rank_support(
        [{"id": "ZERO", "title": "Empty tags", "tags": []}], [], {}, 1
    )
    assert zero_weight[0]["union_weight"] == 0
    assert zero_weight[0]["score"] == 0


def main():
    """Run the selected task checks independently of unfinished task tests."""
    if TEST_TASK not in ("A", "B", "C", "ALL"):
        raise ValueError('TEST_TASK must be "A", "B", "C", or "ALL"')
    if TEST_TASK in ("A", "ALL"):
        test_a_empty_input()
        test_a_reporting_and_preservation()
    if TEST_TASK in ("B", "ALL"):
        test_b_routes_and_closures()
        test_b_boundaries_and_preservation()
    if TEST_TASK in ("C", "ALL"):
        test_c_rankings_and_scores()
        test_c_boundaries_and_preservation()
    print("Selected Part 1 checks passed:", TEST_TASK)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run tests without Python optimization (-O).")
    main()
