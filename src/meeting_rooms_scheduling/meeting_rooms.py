"""Determining the minimum number of meeting rooms needed to hold
a given set of meetings (each a `(start, end)` time interval),
built from scratch via two separately sorted sweeps over start
times and end times - the peak number of meetings happening
*simultaneously* at any moment is exactly the number of rooms
needed, and the two-pointer sweep finds that peak without ever
tracking which specific meeting is in which specific room."""

from __future__ import annotations

__all__ = ["min_meeting_rooms"]


def min_meeting_rooms(meetings: list[tuple[int, int]]) -> int:
    """Returns the minimum number of rooms needed so that every
    meeting in `meetings` (each a `(start, end)` pair, with `end`
    exclusive - a meeting ending at time `t` does not conflict with
    one starting at `t`) can be held without any two overlapping
    meetings sharing the same room.

    Start times and end times are sorted *separately* into two
    lists. Two pointers then walk both lists simultaneously: at
    each step, whichever of the next unprocessed start time or
    next unprocessed end time is smaller determines what happens -
    a start time being smaller means a new meeting has begun
    before any currently-open one has ended, so the number of
    rooms in use right now increases; an end time being smaller
    (or equal) means a meeting has freed up before (or exactly
    when) the next one begins, so a room becomes available and the
    in-use count decreases. The running maximum of "rooms in use"
    across the whole sweep is the answer - it is the true peak
    concurrency, since the sweep processes every start and end
    event across the whole timeline in chronological order,
    regardless of which original meeting each event belonged to.
    """
    if not meetings:
        return 0

    start_times = sorted(start for start, _ in meetings)
    end_times = sorted(end for _, end in meetings)

    rooms_in_use = 0
    max_rooms = 0
    start_index = end_index = 0

    while start_index < len(meetings):
        if start_times[start_index] < end_times[end_index]:
            rooms_in_use += 1
            max_rooms = max(max_rooms, rooms_in_use)
            start_index += 1
        else:
            rooms_in_use -= 1
            end_index += 1

    return max_rooms
