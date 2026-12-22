from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VersionRef:
    """
    Version Identifier.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: str = field()
