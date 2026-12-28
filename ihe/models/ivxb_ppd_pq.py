from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.ppd_pq import PpdPq

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class IvxbPpdPq(PpdPq):
    """
    Parameters
    ----------
    inclusive
        Specifies whether the limit is included in the interval (interval is
        closed) or excluded from the interval (interval is open).
    """

    class Meta:
        name = "IVXB_PPD_PQ"

    inclusive: str = field(
        default="true",
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
