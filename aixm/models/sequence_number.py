from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SequenceNumber:
    """
    Used for the identification of the Time Slice concerned.

    See the AIXM Temporality model for details.
    """

    class Meta:
        name = "sequenceNumber"
        namespace = "http://www.aixm.aero/schema/5.1.1"

    value: int = field()
