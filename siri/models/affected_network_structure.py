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
    :ivar air_submode:
    :ivar bus_submode:
    :ivar coach_submode:
    :ivar metro_submode:
    :ivar rail_submode:
    :ivar tram_submode:
    :ivar water_submode:
    :ivar telecabin_submode:
    :ivar access_mode:
    :ivar all_lines: All LINEs in the network are affected. DEPRECATED
        since SIRI 2.1
    :ivar selected_routes: Only some ROUTEs are affected, LINE level
        information not available. See the RoutesAffected element for
        textual description.
    :ivar affected_section: Only some COMMON SECTIONs are affected, LINE
        level information not available.
    :ivar affected_line: Information about the individual LINEs in the
        network that are affected. If not explicitly overridden, modes
        and submodes will be defaulted to any values present (i) in the
        AffectedNetwork (ii) In the general context.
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
    air_submode: AirSubmode | None = field(
        default=None,
        metadata={
            "name": "AirSubmode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    bus_submode: BusSubmode | None = field(
        default=None,
        metadata={
            "name": "BusSubmode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    coach_submode: CoachSubmode | None = field(
        default=None,
        metadata={
            "name": "CoachSubmode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    metro_submode: MetroSubmode | None = field(
        default=None,
        metadata={
            "name": "MetroSubmode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    rail_submode: RailSubmode | None = field(
        default=None,
        metadata={
            "name": "RailSubmode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    tram_submode: TramSubmode | None = field(
        default=None,
        metadata={
            "name": "TramSubmode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    water_submode: WaterSubmode | None = field(
        default=None,
        metadata={
            "name": "WaterSubmode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    telecabin_submode: TelecabinSubmode | None = field(
        default=None,
        metadata={
            "name": "TelecabinSubmode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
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
    all_lines: EmptyType | None = field(
        default=None,
        metadata={
            "name": "AllLines",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    selected_routes: list[AffectedRouteStructure] = field(
        default_factory=list,
        metadata={
            "name": "SelectedRoutes",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    affected_section: list[AffectedSectionStructure] = field(
        default_factory=list,
        metadata={
            "name": "AffectedSection",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    affected_line: list[AffectedLineStructure] = field(
        default_factory=list,
        metadata={
            "name": "AffectedLine",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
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
