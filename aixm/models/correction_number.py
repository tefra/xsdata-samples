from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CorrectionNumber:
    """
    Used for indicating the order of the corrections of a Time Slice.

    See the AIXM Temporality model for details.
    """

    class Meta:
        name = "correctionNumber"
        namespace = "http://www.aixm.aero/schema/5.1.1"

    value: int = field()
