from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.controlled_zone_table import ControlledZoneTable
from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.payload_publication import PayloadPublication
from datexii.models.predefined_condition_publication_versioned_reference_2 import (
    PredefinedConditionPublicationVersionedReference2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class ControlledZoneTablePublication(PayloadPublication):
    predefined_condition_publication_reference: list[
        PredefinedConditionPublicationVersionedReference2
    ] = field(
        default_factory=list,
        metadata={
            "name": "predefinedConditionPublicationReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    header_information: HeaderInformation = field(
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        }
    )
    controlled_zone_table: list[ControlledZoneTable] = field(
        default_factory=list,
        metadata={
            "name": "controlledZoneTable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
            "min_occurs": 1,
        },
    )
    controlled_zone_table_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_controlledZoneTablePublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
