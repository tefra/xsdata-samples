from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.access_modes_enumeration import AccessModesEnumeration
from siri.models.affected_line_structure import AffectedLineStructure
from siri.models.affected_operator_structure import AffectedOperatorStructure
from siri.models.affected_route_structure import AffectedRouteStructure
from siri.models.affected_section_structure import AffectedSectionStructure
from siri.models.air_submode import AirSubmode
from siri.models.bus_submode import BusSubmode
from siri.models.coach_submode import CoachSubmode
from siri.models.empty_type import EmptyType
from siri.models.extensions_1 import Extensions1
from siri.models.metro_submode import MetroSubmode
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.network_ref_structure import NetworkRefStructure
from siri.models.rail_submode import RailSubmode
from siri.models.telecabin_submode import TelecabinSubmode
from siri.models.tram_submode import TramSubmode
from siri.models.vehicle_mode import VehicleMode
from siri.models.water_submode import WaterSubmode

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedNetworkStructure:
    """
    Type for information about the parts of the network affected by an
    incident.

    If not explicitly overridden, modes and submodes will be defaulted to
    any values present in the general context.

    :ivar affected_operator: Operators of LINEs affected by incident.
        Overrides any value specified for (i) General Context.
        DEPRECATED since SIRI 2.1
    :ivar network_ref: Network of affected LINE. If absent, may be taken
        from context.
    :ivar network_name: Name of Network. (Unbounded since SIRI 2.0)
    :ivar routes_affected: Textual description of overall routes
        affected. Should correspond to any structured description in the
        AffectedLines element. (Unbounded since SIRI 2.0)
    :ivar vehicle_mode:
    :ivar choice:
    :ivar access_mode:
    :ivar choice_1:
    :ivar extensions:
    """

    affected_operator: list[AffectedOperatorStructure] = field(
        default_factory=list,
        metadata={
            "name": "AffectedOperator",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    network_ref: NetworkRefStructure | None = field(
        default=None,
        metadata={
            "name": "NetworkRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    network_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "NetworkName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    routes_affected: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "RoutesAffected",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_mode: VehicleMode | None = field(
        default=None,
        metadata={
            "name": "VehicleMode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    choice: (
        AirSubmode
        | BusSubmode
        | CoachSubmode
        | MetroSubmode
        | RailSubmode
        | TramSubmode
        | WaterSubmode
        | TelecabinSubmode
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AirSubmode",
                    "type": AirSubmode,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "BusSubmode",
                    "type": BusSubmode,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "CoachSubmode",
                    "type": CoachSubmode,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "MetroSubmode",
                    "type": MetroSubmode,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "RailSubmode",
                    "type": RailSubmode,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TramSubmode",
                    "type": TramSubmode,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "WaterSubmode",
                    "type": WaterSubmode,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TelecabinSubmode",
                    "type": TelecabinSubmode,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    access_mode: AccessModesEnumeration | None = field(
        default=None,
        metadata={
            "name": "AccessMode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    choice_1: list[
        EmptyType
        | AffectedRouteStructure
        | AffectedSectionStructure
        | AffectedLineStructure
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AllLines",
                    "type": EmptyType,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "SelectedRoutes",
                    "type": AffectedRouteStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "AffectedSection",
                    "type": AffectedSectionStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "AffectedLine",
                    "type": AffectedLineStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
