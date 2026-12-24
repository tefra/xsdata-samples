from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.definition_base_type import DefinitionBaseType
from aixm.models.remarks import Remarks

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DefinitionType(DefinitionBaseType):
    remarks: Remarks | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
