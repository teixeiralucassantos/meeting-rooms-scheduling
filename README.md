# meeting-rooms-scheduling

Determining the minimum number of meeting rooms needed to hold a
given set of meetings, built entirely from scratch via two
separately sorted sweeps over start times and end times.

## Decisions worth knowing

- **The peak number of meetings happening *simultaneously* at any
  moment is exactly the number of rooms needed** - this is the
  core insight; the algorithm never tracks which specific meeting
  occupies which specific room, only how many are concurrently
  active at the busiest moment.
- **Start times and end times are sorted *separately* into two
  lists**, then walked with two independent pointers - this is
  what lets a single linear sweep process every start-or-end event
  across the whole timeline in chronological order, without
  needing to know which original meeting each event belonged to.
- **At each step, a smaller start time means a room count
  increase; a smaller-or-equal end time means a decrease** - the
  tie-breaking (end time wins when equal) encodes that a meeting
  ending at time `t` does not conflict with one starting at `t`,
  so the room frees up first before the new one claims it.
- **The running maximum of "rooms in use" across the whole sweep
  is the answer** - since the sweep visits every event in true
  chronological order, this maximum is the genuine peak
  concurrency, not an approximation.

## Usage

```python
from meeting_rooms_scheduling import min_meeting_rooms

min_meeting_rooms([(0, 30), (5, 10), (15, 20)])  # 2
min_meeting_rooms([(7, 10), (2, 4)])             # 1
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: a day's-calendar-room-
booking scenario, non-overlapping and back-to-back cases, a fully-
overlapping case, degenerate cases, and 150 random meeting sets
matched against an independent per-timestep brute-force
concurrency scan.

- `test_many_random_meeting_sets_match_a_timestep_scan_reference`
  is the strongest available correctness check - confirming the
  sweep's event-ordering logic, and its tie-breaking between
  simultaneous starts and ends, is correct across many random
  meeting sets.

## Known limitations

- Treats `end` as exclusive (a meeting ending at `t` does not
  conflict with one starting at `t`); a scheduling system using an
  inclusive-end convention would need the tie-breaking comparison
  flipped.
- Assumes every meeting's `end` is strictly after its `start`; a
  zero-length or inverted interval is not validated and would
  produce an unspecified result.
