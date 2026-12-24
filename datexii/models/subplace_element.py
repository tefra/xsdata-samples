from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.common_components import CommonComponents
from datexii.models.element_descriptor_enum_2 import ElementDescriptorEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.hierarchy_element_general import HierarchyElementGeneral

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class SubplaceElement(HierarchyElementGeneral):
    subplace_type: ElementDescriptorEnum2 | None = field(
        default=None,
        metadata={
            "name": "subplaceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    common_components: CommonComponents | None = field(
        default=None,
        metadata={
            "name": "commonComponents",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    subplace_element_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_subplaceElementExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
