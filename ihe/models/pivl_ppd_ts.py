from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.calendar_cycle_one_letter import CalendarCycleOneLetter
from ihe.models.calendar_cycle_two_letter_value import (
    CalendarCycleTwoLetterValue,
)
from ihe.models.ivl_ppd_ts import IvlPpdTs
from ihe.models.ppd_pq import PpdPq
from ihe.models.sxcm_ppd_ts import SxcmPpdTs

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PivlPpdTs(SxcmPpdTs):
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
    phase
        A prototype of the repeating interval specifying the duration of
        each occurrence and anchors the periodic interval sequence at a
        certain point in time.
    period
        A time duration specifying a reciprocal measure of the frequency at
        which the periodic interval repeats.
    alignment
        Specifies if and how the repetitions are aligned to the cycles of
        the underlying calendar (e.g., to distinguish every 30 days from
        "the 5th of every month".) A non-aligned periodic interval recurs
        independently from the calendar. An aligned periodic interval is
        synchronized with the calendar.
    institution_specified
        Indicates whether the exact timing is up to the party executing the
        schedule (e.g., to distinguish "every 8 hours" from "3 times a
        day".)
    """

    class Meta:
        name = "PIVL_PPD_TS"

    phase: IvlPpdTs | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    period: PpdPq | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    alignment: (
        CalendarCycleOneLetter | str | CalendarCycleTwoLetterValue | None
    ) = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[^\t\n\r ]+)$",
        },
    )
    institution_specified: str = field(
        default="false",
        metadata={
            "name": "institutionSpecified",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
