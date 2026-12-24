from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.activation_status_enum_2 import ActivationStatusEnum2
from datexii.models.activation_type_enum_2 import ActivationTypeEnum2
from datexii.models.alternative_mobility_options import (
    AlternativeMobilityOptions,
)
from datexii.models.controlled_zone_regulation import ControlledZoneRegulation
from datexii.models.controlled_zone_summary import ControlledZoneSummary
from datexii.models.controlled_zone_table_publication_versioned_reference import (
    ControlledZoneTablePublicationVersionedReference,
)
from datexii.models.controlled_zone_type_enum_2 import ControlledZoneTypeEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.rates_1 import Rates1
from datexii.models.traffic_regulation_order import TrafficRegulationOrder

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class ControlledZone:
    name: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    controlled_zone_type: list[ControlledZoneTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "controlledZoneType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    record_version_time: XmlDateTime = field(
        metadata={
            "name": "recordVersionTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        }
    )
    activation_type: ActivationTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "activationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    status: ActivationStatusEnum2 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        }
    )
    dynamic_activation_publication_source: (
        ControlledZoneTablePublicationVersionedReference | None
    ) = field(
        default=None,
        metadata={
            "name": "dynamicActivationPublicationSource",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    controlled_zone_summary: ControlledZoneSummary | None = field(
        default=None,
        metadata={
            "name": "controlledZoneSummary",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    traffic_regulation_order: list[TrafficRegulationOrder] = field(
        default_factory=list,
        metadata={
            "name": "trafficRegulationOrder",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    controlled_zone_regulation: list[ControlledZoneRegulation] = field(
        default_factory=list,
        metadata={
            "name": "controlledZoneRegulation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    tariff_information: list[Rates1] = field(
        default_factory=list,
        metadata={
            "name": "tariffInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    alternative_mobility_options: list[AlternativeMobilityOptions] = field(
        default_factory=list,
        metadata={
            "name": "alternativeMobilityOptions",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    controlled_zone_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_controlledZoneExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
