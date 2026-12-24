from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.fault_severity_enum_2 import FaultSeverityEnum2
from datexii.models.fault_urgency_enum_2 import FaultUrgencyEnum2
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class Fault:
    fault_identifier: str | None = field(
        default=None,
        metadata={
            "name": "faultIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    fault_description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "faultDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    fault_creation_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "faultCreationTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    fault_last_update_time: XmlDateTime = field(
        metadata={
            "name": "faultLastUpdateTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    fault_impact_severity: FaultSeverityEnum2 | None = field(
        default=None,
        metadata={
            "name": "faultImpactSeverity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    fault_urgency_to_rectify: FaultUrgencyEnum2 | None = field(
        default=None,
        metadata={
            "name": "faultUrgencyToRectify",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    manufacturer_fault_code: str | None = field(
        default=None,
        metadata={
            "name": "manufacturerFaultCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    fault_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_faultExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
