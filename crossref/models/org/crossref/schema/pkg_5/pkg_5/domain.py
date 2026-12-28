from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Domain:
    """
    A domain name or subdomain name (e.g. www.psychoceramics.org or
    psychoceramics.org).

    It is used to identify when a referring URL is coming from a Crossmark
    domain.
    """

    class Meta:
        name = "domain"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 4,
            "max_length": 1024,
            "pattern": r"^(?:[A-Za-z0-9_]+([-.][A-Za-z0-9_]+)*\.[A-Za-z0-9_]+([-.][A-Za-z0-9_]+)*)$",
        }
    )
