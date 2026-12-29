from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from .authority_ref import AuthorityRef
from .equipment_version_structure import EquipmentVersionStructure
from .general_organisation_ref import GeneralOrganisationRef
from .management_agent_ref import ManagementAgentRef
from .multilingual_string import MultilingualString
from .online_service_operator_ref import OnlineServiceOperatorRef
from .operator_ref import OperatorRef
from .organisation_ref import OrganisationRef
from .other_organisation_ref import OtherOrganisationRef
from .retail_consortium_ref import RetailConsortiumRef
from .service_booking_arrangement_version_structure import (
    ServiceBookingArrangementVersionStructure,
)
from .service_booking_arrangements_rel_structure import (
    ServiceBookingArrangementsRelStructure,
)
from .serviced_organisation_ref import ServicedOrganisationRef
from .topographic_place_ref import TopographicPlaceRef
from .travel_agent_ref import TravelAgentRef
from .type_of_mobility_service_ref import TypeOfMobilityServiceRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MobilityServiceVersionStructure(EquipmentVersionStructure):
    """
    Type for a MOBILITY SERVICE.

    Attributes:
        short_name: Short Name for service
        start_date: Start date from when services are available
        type_of_mobility_service_ref:
        organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref:
        topographic_place_ref:
        service_booking_arrangements_or_service_booking_arrangements:
    """

    class Meta:
        name = "MobilityService_VersionStructure"

    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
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
    type_of_mobility_service_ref: TypeOfMobilityServiceRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfMobilityServiceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref: (
        RetailConsortiumRef
        | OnlineServiceOperatorRef
        | GeneralOrganisationRef
        | ManagementAgentRef
        | ServicedOrganisationRef
        | TravelAgentRef
        | OtherOrganisationRef
        | AuthorityRef
        | OperatorRef
        | OrganisationRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "RetailConsortiumRef",
                    "type": RetailConsortiumRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OnlineServiceOperatorRef",
                    "type": OnlineServiceOperatorRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "GeneralOrganisationRef",
                    "type": GeneralOrganisationRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ManagementAgentRef",
                    "type": ManagementAgentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServicedOrganisationRef",
                    "type": ServicedOrganisationRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TravelAgentRef",
                    "type": TravelAgentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OtherOrganisationRef",
                    "type": OtherOrganisationRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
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
                {
                    "name": "OrganisationRef",
                    "type": OrganisationRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    topographic_place_ref: TopographicPlaceRef | None = field(
        default=None,
        metadata={
            "name": "TopographicPlaceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    service_booking_arrangements_or_service_booking_arrangements: (
        ServiceBookingArrangementsRelStructure
        | ServiceBookingArrangementVersionStructure
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "serviceBookingArrangements",
                    "type": ServiceBookingArrangementsRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServiceBookingArrangements",
                    "type": ServiceBookingArrangementVersionStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
