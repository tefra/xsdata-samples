from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration, XmlTime

from .purchase_action_enumeration import PurchaseActionEnumeration
from .purchase_moment_enumeration import PurchaseMomentEnumeration
from .purchase_when_enumeration import PurchaseWhenEnumeration
from .time_interval_ref_structure import TimeIntervalRefStructure
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PurchaseWindowVersionStructure(UsageParameterVersionStructure):
    """
    Type for PURCHASE WINDOW.

    Attributes:
        purchase_action: Action governed by Purchase Window. default is
            purchase. See allowed values.+v1.1
        purchase_when: When ticket can be purchased. See allowed values.
        latest_time: Latest time on specified last day when ticket can
            be purchased.
        minimum_period_before_departure: Minimum period before departure
            that purchase must be made.
        minimum_period_interval_ref: Minimum period before departure
            that purchase must be made - as arbitrary interval.
        maximum_period_before_departure: Maximum period before departure
            that purchase can be made.
        maximum_period_interval_ref: Maximum period before departure
            that purchase must be made - as arbitrary interval.
        purchase_moment: Permitted moments of purchase. See allowed
            values +v1.1
    """

    class Meta:
        name = "PurchaseWindow_VersionStructure"

    purchase_action: PurchaseActionEnumeration | None = field(
        default=None,
        metadata={
            "name": "PurchaseAction",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    purchase_when: PurchaseWhenEnumeration | None = field(
        default=None,
        metadata={
            "name": "PurchaseWhen",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "advanceAndDayOfTravel",
        },
    )
    latest_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "LatestTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_period_before_departure: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumPeriodBeforeDeparture",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_period_interval_ref: TimeIntervalRefStructure | None = field(
        default=None,
        metadata={
            "name": "MinimumPeriodIntervalRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_period_before_departure: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumPeriodBeforeDeparture",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_period_interval_ref: TimeIntervalRefStructure | None = field(
        default=None,
        metadata={
            "name": "MaximumPeriodIntervalRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    purchase_moment: Sequence[PurchaseMomentEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "PurchaseMoment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
