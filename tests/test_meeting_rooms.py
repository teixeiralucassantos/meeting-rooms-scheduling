import random

from meeting_rooms_scheduling import min_meeting_rooms


def _brute_force(meetings):
    if not meetings:
        return 0
    max_time = max(end for _, end in meetings)
    peak = 0
    for t in range(max_time):
        count = sum(1 for start, end in meetings if start <= t < end)
        peak = max(peak, count)
    return peak


class TestMinMeetingRooms:
    def test_a_classic_example_needing_two_rooms(self):
        assert min_meeting_rooms([(0, 30), (5, 10), (15, 20)]) == 2

    def test_non_overlapping_meetings_need_one_room(self):
        assert min_meeting_rooms([(7, 10), (2, 4)]) == 1

    def test_no_meetings(self):
        assert min_meeting_rooms([]) == 0

    def test_a_single_meeting(self):
        assert min_meeting_rooms([(1, 5)]) == 1

    def test_back_to_back_meetings_do_not_overlap(self):
        """A meeting ending at time t and another starting at
        time t do not conflict, since end is treated as exclusive
        - this exercises the tie-breaking rule in the sweep
        directly (an end time equal to a start time frees the
        room first)."""
        assert min_meeting_rooms([(1, 5), (5, 10)]) == 1

    def test_all_meetings_overlapping_at_one_point(self):
        assert min_meeting_rooms([(0, 10), (1, 9), (2, 8), (3, 7)]) == 4


class TestRandomStressAgainstBruteForce:
    def test_many_random_meeting_sets_match_a_timestep_scan_reference(self):
        """The core correctness property: the two-pointer sorted-
        start/end sweep must find exactly the same peak
        concurrency as a brute-force reference that checks every
        integer timestep directly for how many meetings are
        active - confirming the sweep's event-ordering logic
        (and its tie-breaking between simultaneous starts and
        ends) is correct, across many random meeting sets."""
        rng = random.Random(1)
        for _ in range(150):
            n = rng.randint(0, 8)
            meetings = []
            for _ in range(n):
                start = rng.randint(0, 20)
                end = start + rng.randint(1, 10)
                meetings.append((start, end))
            assert min_meeting_rooms(meetings) == _brute_force(meetings)
