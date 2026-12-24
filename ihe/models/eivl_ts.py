from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.eivl_event import EivlEvent
from ihe.models.ivl_pq import IvlPq
from ihe.models.sxcm_ts import SxcmTs

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class EivlTs(SxcmTs):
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
        name = "EIVL_TS"

    event: EivlEvent | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    offset: IvlPq | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
