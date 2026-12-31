from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.ppd_ts import PpdTs

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class IvxbPpdTs(PpdTs):
    """
    :ivar inclusive: Specifies whether the limit is included in the
        interval (interval is closed) or excluded from the interval
        (interval is open).
    """

    class Meta:
        name = "IVXB_PPD_TS"

    inclusive: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
