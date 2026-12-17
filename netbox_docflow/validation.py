"""Pure input validation for network documentation."""

from ipaddress import ip_network


def strict_cidr(value):
    """Return a canonical network, rejecting host bits and non-CIDR masks."""
    value = value.strip()
    address, separator, mask = value.partition("/")
    if not separator or not mask.isascii() or not mask.isdecimal() or "%" in address:
        raise ValueError("Enter an IPv4 or IPv6 prefix with an explicit CIDR mask.")
    try:
        network = ip_network(value, strict=True)
    except ValueError as exc:
        raise ValueError("Enter a valid network address and mask without host bits.") from exc
    if network.prefixlen == 0:
        raise ValueError("NetBox does not permit a /0 prefix.")
    return str(network)
