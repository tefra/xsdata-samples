from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import ForwardRef

from .administrative_zone_ref import AdministrativeZoneRef
from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .authority_ref import AuthorityRef
from .codespace_assignments_rel_structure import (
    CodespaceAssignmentsRelStructure,
)
from .containment_aggregation_structure import ContainmentAggregationStructure
from .general_organisation_ref import GeneralOrganisationRef
from .management_agent_ref import ManagementAgentRef
from .online_service_operator_ref import OnlineServiceOperatorRef
from .operator_ref import OperatorRef
from .organisation_ref import OrganisationRef
from .other_organisation_ref import OtherOrganisationRef
from .public_code_structure import PublicCodeStructure
from .responsibility_sets_rel_structure import ResponsibilitySetsRelStructure
from .retail_consortium_ref import RetailConsortiumRef
from .serviced_organisation_ref import ServicedOrganisationRef
from .travel_agent_ref import TravelAgentRef
from .zone_version_structure import ZoneVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AdministrativeZonesRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of ADMINISTRATIVE ZONEs.
    """

    class Meta:
        name = "administrativeZones_RelStructure"

    administrative_zone_ref_or_transport_administrative_zone_or_administrative_zone: Sequence[
        AdministrativeZoneRef
        | TransportAdministrativeZone
        | AdministrativeZone
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AdministrativeZoneRef",
                    "type": AdministrativeZoneRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TransportAdministrativeZone",
                    "type": ForwardRef("TransportAdministrativeZone"),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "AdministrativeZone",
                    "type": ForwardRef("AdministrativeZone"),
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class AdministrativeZoneVersionStructure(ZoneVersionStructure):
    """
    Type for an ADMINISTRATIVE ZONE.

    Attributes:
        public_code: Public Code associated with ADMINISTRATIVE ZONE.
        organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref:
        responsibilities: RESPONSIBILITY SETs allocated to
            ADMINISTRATIVE ZONE.
        codespace_assignments: CODESPACEs belonging to ADMINISTRATIVE
            ZONE.
        subzones: Subzones of ADMINISTRATIVE Zone; ie. strict subzones
            that are administrative subdivisions of the parent. These
            should not contradict Parent ZONE references..
    """

    class Meta:
        name = "AdministrativeZone_VersionStructure"

    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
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
    responsibilities: ResponsibilitySetsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    codespace_assignments: CodespaceAssignmentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "codespaceAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    subzones: AdministrativeZonesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class AdministrativeZone(AdministrativeZoneVersionStructure):
    """
    A ZONE relating to the management responsibilities of an ORGANISATION.

    For example to allocate bus stop identifiers for a region.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class TransportAdministrativeZoneVersionStructure(
    AdministrativeZoneVersionStructure
):
    """
    Type for an TRANSPORT ADMINISTRATIVE ZONE.

    Attributes:
        vehicle_modes: PUBLIC TRANSPORT MODEs for which this zone
            applies. Default is all.
    """

    class Meta:
        name = "TransportAdministrativeZone_VersionStructure"

    vehicle_modes: Sequence[AllPublicTransportModesEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "VehicleModes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "all",
            "tokens": True,
        },
    )


@dataclass(kw_only=True)
class TransportAdministrativeZone(TransportAdministrativeZoneVersionStructure):
    """
    A ZONE relating to the management responsibilities of an ORGANISATION.

    For example to allocate bus stop identifiers for a region.

    Attributes:
        id: Identifier of TRANSPORT ADMINISTRATIVE ZONE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
