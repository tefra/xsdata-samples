from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.identified_object_type import IdentifiedObjectType
from aixm.models.minimum_occurs import MinimumOccurs

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractGeneralOperationParameterType(IdentifiedObjectType):
    minimum_occurs: MinimumOccurs | None = field(
        default=None,
        metadata={
            "name": "minimumOccurs",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
