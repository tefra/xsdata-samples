from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.eivl_event import EivlEvent
from ihe.models.ivl_ppd_pq import IvlPpdPq
from ihe.models.sxcm_ppd_ts import SxcmPpdTs

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class EivlPpdTs(SxcmPpdTs):
    """
    Note: because this type is defined as an extension of SXCM_T, all of
    the attributes and elements accepted for T are also accepted by this
    definition.

    However, they are NOT allowed by the normative description of this
    type. Unfortunately, we cannot write a general purpose schematron
    contraints to provide that extra validation, thus applications must be
    aware that instance (fragments) that pass validation with this might
    might still not be legal.

    Parameters
    ----------
    event
        A code for a common (periodical) activity of daily living based on
        which the event related periodic interval is specified.
    offset
        An interval of elapsed time (duration, not absolute point in time)
        that marks the offsets for the beginning, width and end of the
        event-related periodic interval measured from the time each such
        event actually occurred.
    """

    class Meta:
        name = "EIVL_PPD_TS"

    event: EivlEvent | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    offset: IvlPpdPq | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
