from classes import TimingPoint

def map_line_to_timing_point(line: str) -> TimingPoint:
    values: List[str] = line.split(',')
    if len(values) != 8:
        raise Exception(f"Timing point line was incorrect: {values}")

    return TimingPoint(
        time=int(values[0]),
        beat_length=float(values[1]),
        meter=int(values[2]),
        uninherited=(values[6] != "0"),
    )

