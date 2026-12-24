from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.controlled_zone import ControlledZone
from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class ControlledZoneTable:
    controlled_zone_table_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "controlledZoneTableName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    table_version_time: XmlDateTime = field(
        metadata={
            "name": "tableVersionTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        }
    )
    information_manager: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "informationManager",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    controlled_zone: list[ControlledZone] = field(
        default_factory=list,
        metadata={
            "name": "controlledZone",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    uvar_zone: list[ControlledZone] = field(
        default_factory=list,
        metadata={
            "name": "uvarZone",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    controlled_zone_table_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_controlledZoneTableExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
