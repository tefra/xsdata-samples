from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.catalogue_information import CatalogueInformation
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.operational_device_state_enum_2 import (
    OperationalDeviceStateEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class OperationalState:
    operational_device_state: OperationalDeviceStateEnum2 = field(
        metadata={
            "name": "operationalDeviceState",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    state_description: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "name": "stateDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    last_state_change: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastStateChange",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    last_state_update: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastStateUpdate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    operational_state_catalogue_information: CatalogueInformation | None = (
        field(
            default=None,
            metadata={
                "name": "operationalStateCatalogueInformation",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            },
        )
    )
    operational_state_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operationalStateExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
