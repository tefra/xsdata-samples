from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import DataManagedObjectStructure
from .info_links_rel_structure import InfoLinksRelStructure
from .multilingual_string import MultilingualString
from .private_code import PrivateCode
from .public_code_structure import PublicCodeStructure
from .type_of_equipment_ref import TypeOfEquipmentRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EquipmentVersionStructure(DataManagedObjectStructure):
    """
    Type for EQUIPMENT.

    Attributes:
        name: Name of EQUIPMENT.
        private_code: DEPRECATED - use privateCodes. -v2.0
        public_code: A Public code which may be displayed on equipment
            to identify it.
        image: Default image for EQUIPMENT.
        type_of_equipment_ref:
        description: Further description or other comment for EQUIPMENT.
        note: Further description or other comment for internal use by
            OPERATOR.
        info_links: INFO LINKs associated with EQUIPMENT +v1.1
        out_of_service: Whether the EQUIPMENT is out of service for
            protracted time. A separate Real time services should be
            used for short term outages. e.g. SIRI FM.
        monitored: Whether real-time data is normally available for the
            EQUIPMENT.
    """

    class Meta:
        name = "Equipment_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    image: str | None = field(
        default=None,
        metadata={
            "name": "Image",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_equipment_ref: TypeOfEquipmentRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfEquipmentRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    note: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Note",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    info_links: InfoLinksRelStructure | None = field(
        default=None,
        metadata={
            "name": "infoLinks",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    out_of_service: bool | None = field(
        default=None,
        metadata={
            "name": "OutOfService",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    monitored: bool | None = field(
        default=None,
        metadata={
            "name": "Monitored",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
