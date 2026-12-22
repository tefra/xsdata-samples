from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class UnknownReason:
    """
    DEPRECATED since SIRI 2.1 (TPEG Pti18_0 - unknown event reason).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: str = field()
