"""Presentation helpers for NetBox DocFlow."""


def format_vlan_id_ranges(ranges):
    """Format validated VLAN ID ranges using inclusive endpoints."""
    if ranges is None:
        return None

    formatted = []

    for interval in ranges:
        lower = interval.lower
        upper = interval.upper

        if lower is None or upper is None:
            formatted.append(str(interval))
            continue

        first = lower if interval.lower_inc else lower + 1
        last = upper if interval.upper_inc else upper - 1

        formatted.append(
            str(first) if first == last else f"{first}-{last}"
        )

    return ", ".join(formatted)
