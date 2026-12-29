from __future__ import annotations

from dataclasses import dataclass, field

from .general_group_of_entities_version_structure import (
    GeneralGroupOfEntitiesVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeneralGroupOfEntities(GeneralGroupOfEntitiesVersionStructure):
    """
    A grouping of ENTITies which will be commonly referenced for a specific
    purpose.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
