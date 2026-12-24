from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.common_components import CommonComponents
from datexii.models.extension_type import ExtensionType
from datexii.models.hierarchy_element_general import HierarchyElementGeneral

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class Campus(HierarchyElementGeneral):
    common_components: CommonComponents | None = field(
        default=None,
        metadata={
            "name": "commonComponents",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    campus_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_campusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
