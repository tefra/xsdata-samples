from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .dated_special_service_version_structure import (
    DatedSpecialServiceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DatedSpecialService(DatedSpecialServiceVersionStructure):
    """
    A particular journey of a vehicle on a particular OPERATING DAY
    including all modifications possibly decided by the control staff.

    Attributes:
        service_alteration_type: Type of Service alteration. Default is
            planned. +v2.0
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    service_alteration_type: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
