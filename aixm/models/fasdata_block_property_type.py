from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.fasdata_block import FasdataBlock

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FasdataBlockPropertyType(AbstractAixmpropertyType):
    class Meta:
        name = "FASDataBlockPropertyType"

    fasdata_block: FasdataBlock | None = field(
        metadata={
            "name": "FASDataBlock",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
