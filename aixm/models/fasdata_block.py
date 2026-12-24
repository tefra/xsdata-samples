from __future__ import annotations

from dataclasses import dataclass

from aixm.models.fasdata_block_type import FasdataBlockType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FasdataBlock(FasdataBlockType):
    class Meta:
        name = "FASDataBlock"
        namespace = "http://www.aixm.aero/schema/5.1.1"
