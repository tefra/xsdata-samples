from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.md_topology_level_code import MdTopologyLevelCode
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdTopologyLevelCodePropertyType:
    class Meta:
        name = "MD_TopologyLevelCode_PropertyType"

    md_topology_level_code: MdTopologyLevelCode | None = field(
        default=None,
        metadata={
            "name": "MD_TopologyLevelCode",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "namespace": "http://www.isotc211.org/2005/gco",
            "pattern": r"other:\w{2,}",
        },
    )
