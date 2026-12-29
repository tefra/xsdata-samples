from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate, XmlDuration, XmlTime

from .activation_means_enumeration import ActivationMeansEnumeration
from .blackout_start_enumeration import BlackoutStartEnumeration
from .entity_in_version_structure import DayTypesRelStructure
from .fixed_start_window_structure import FixedStartWindowStructure
from .usage_end_enumeration import UsageEndEnumeration
from .usage_parameter_version_structure import UsageParameterVersionStructure
from .usage_start_constraint_type_enumeration import (
    UsageStartConstraintTypeEnumeration,
)
from .usage_trigger_enumeration import UsageTriggerEnumeration
from .usage_validity_type_enumeration import UsageValidityTypeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UsageValidityPeriodVersionStructure(UsageParameterVersionStructure):
    """
    Type for USAGE VALIDITY PERIOD.

    Attributes:
        validity_period_type: Nature of USAGE VALIDITY PERIOD.
        usage_trigger: Event triggering usage period.
        usage_end: Event triggering end of usage period.
        standard_duration: Duration of USAGE VALIDITY PERIOD.
        activation_means: Means of activating start of period.
        start_date: Start date of USAGE VALIDITY PERIOD.
        start_time: Start time of USAGE VALIDITY PERIOD.
        end_date: End Date of USAGE VALIDITY PERIOD.
        end_time: End time of USAGE VALIDITY PERIOD.
        usage_start_constraint_type: Whether start type of trip or pass
            is variable or fixed. +v1.1
        start_only_on: If UsageStartConstraintType is "fixed", then
            allowed days to start on can be indicated by a DAY TYPE, for
            example Monday, 1st of Month, Start of Quarter, etc.
            (Applies mainly to Passes.)
        fixed_start_window: If UsageStartConstraintType is "fixedWindow"
            , then can specify a window relative to booked train for
            alternative services that may be used. +v1.1
        blackout_use: Interaction with blackout periods.
    """

    class Meta:
        name = "UsageValidityPeriod_VersionStructure"

    validity_period_type: UsageValidityTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "ValidityPeriodType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    usage_trigger: UsageTriggerEnumeration | None = field(
        default=None,
        metadata={
            "name": "UsageTrigger",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    usage_end: UsageEndEnumeration | None = field(
        default=None,
        metadata={
            "name": "UsageEnd",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    standard_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "StandardDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    activation_means: Sequence[ActivationMeansEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "ActivationMeans",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    start_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "StartDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "StartTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "EndDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "EndTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    usage_start_constraint_type: UsageStartConstraintTypeEnumeration | None = (
        field(
            default=None,
            metadata={
                "name": "UsageStartConstraintType",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
                "empty_value": "variable",
            },
        )
    )
    start_only_on: DayTypesRelStructure | None = field(
        default=None,
        metadata={
            "name": "startOnlyOn",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fixed_start_window: FixedStartWindowStructure | None = field(
        default=None,
        metadata={
            "name": "FixedStartWindow",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    blackout_use: BlackoutStartEnumeration | None = field(
        default=None,
        metadata={
            "name": "BlackoutUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
