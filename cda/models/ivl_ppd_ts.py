from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.ivxb_ppd_ts import IvxbPpdTs
from cda.models.ppd_pq import PpdPq
from cda.models.ppd_ts import PpdTs
from cda.models.sxcm_ppd_ts import SxcmPpdTs

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class IvlPpdTs(SxcmPpdTs):
    """
    :ivar low: The low limit of the interval.
    :ivar width: The difference between high and low boundary. The
        purpose of distinguishing a width property is to handle all
        cases of incomplete information symmetrically. In any interval
        representation only two of the three properties high, low, and
        width need to be stated and the third can be derived.
    :ivar high: The high limit of the interval.
    :ivar center: The arithmetic mean of the interval (low plus high
        divided by 2). The purpose of distinguishing the center as a
        semantic property is for conversions of intervals from and to
        point values.
    """

    class Meta:
        name = "IVL_PPD_TS"

    low: IvxbPpdTs | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    width: PpdPq | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    high: IvxbPpdTs | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    center: PpdTs | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
