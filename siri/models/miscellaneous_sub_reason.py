from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class MiscellaneousSubReason:
    """
    DEPRECATED and changed to nmtoken since SIRI 2.1 (TPEG Pti19 -
    Miscellaneous Event Reason).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: str = field()
