from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionVersion:
    """
    Type for CONTROL ACTION version number if entry is update from a
    previous version.

    Unique within Control Action, monotonically increasing.
    """

    value: int = field()
