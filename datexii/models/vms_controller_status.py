from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.vms_controller_fault import VmsControllerFault
from datexii.models.vms_controller_status_vms_index_vms_status import (
    VmsControllerStatusVmsIndexVmsStatus,
)
from datexii.models.vms_controller_table_versioned_reference_1 import (
    VmsControllerTableVersionedReference1,
)
from datexii.models.vms_controller_versioned_reference_1 import (
    VmsControllerVersionedReference1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsControllerStatus:
    vms_controller_table_reference: VmsControllerTableVersionedReference1 = (
        field(
            metadata={
                "name": "vmsControllerTableReference",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/vms",
            }
        )
    )
    vms_controller_reference: VmsControllerVersionedReference1 = field(
        metadata={
            "name": "vmsControllerReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    status_update_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "statusUpdateTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    information_manager_override: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "informationManagerOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_status: list[VmsControllerStatusVmsIndexVmsStatus] = field(
        default_factory=list,
        metadata={
            "name": "vmsStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_controller_fault: list[VmsControllerFault] = field(
        default_factory=list,
        metadata={
            "name": "vmsControllerFault",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_controller_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vmsControllerStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
