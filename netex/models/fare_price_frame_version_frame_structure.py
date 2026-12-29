from __future__ import annotations

from dataclasses import dataclass, field

from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .authority_ref import AuthorityRef
from .common_version_frame_structure import CommonVersionFrameStructure
from .fare_prices_in_frame_rel_structure import FarePricesInFrameRelStructure
from .fare_tables_in_frame_rel_structure import FareTablesInFrameRelStructure
from .notice_assignments_in_frame_rel_structure import (
    NoticeAssignmentsInFrameRelStructure,
)
from .notices_in_frame_rel_structure import NoticesInFrameRelStructure
from .operator_ref import OperatorRef
from .pricing_parameter_set import PricingParameterSet

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FarePriceFrameVersionFrameStructure(CommonVersionFrameStructure):
    """
    Type for a FARE PRICE FRAME.

    Attributes:
        mode: Default PUBLIC TRANSPORT MODE.
        transport_organisation_ref:
        pricing_parameter_set:
        notices: NOTICEs in frame.
        notice_assignments: NOTICE ASSIGNMENTs in frame.
        price_groups: PRICE GROUPs in FRAME.
        fare_tables: FARE TABLEs in FRAME.
    """

    class Meta:
        name = "FarePriceFrame_VersionFrameStructure"

    mode: AllPublicTransportModesEnumeration | None = field(
        default=None,
        metadata={
            "name": "Mode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    transport_organisation_ref: AuthorityRef | OperatorRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AuthorityRef",
                    "type": AuthorityRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OperatorRef",
                    "type": OperatorRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    pricing_parameter_set: PricingParameterSet | None = field(
        default=None,
        metadata={
            "name": "PricingParameterSet",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    notices: NoticesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    notice_assignments: NoticeAssignmentsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "noticeAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    price_groups: FarePricesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "priceGroups",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fare_tables: FareTablesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "fareTables",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
