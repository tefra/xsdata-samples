from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PersonnelSubReason:
    """
    DEPRECATED and changed to nmtoken since SIRI 2.1 (TPEG Pti20 -
    Personnel Event Reason).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: str = field()
