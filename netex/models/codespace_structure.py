from __future__ import annotations

from dataclasses import dataclass, field

from .entity_structure import EntityStructure
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CodespaceStructure(EntityStructure):
    """
    Type for CODESPACE.

    Attributes:
        xmlns: Prefix used to identify CODESPACE, e.g. 'napt', 'oda',
            'ratp' etc.
        xmlns_url: CODESPACE path. The URL associated which with the
            CODESPACE defines a unique system for identifying objects
            within the CODESPACE.
        description: Description of CODESPACE.
        data_source_ref: Data Source of ENTITY.
    """

    xmlns: str = field(
        metadata={
            "name": "Xmlns",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    xmlns_url: str | None = field(
        default=None,
        metadata={
            "name": "XmlnsUrl",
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
    data_source_ref: str | None = field(
        default=None,
        metadata={
            "name": "dataSourceRef",
            "type": "Attribute",
        },
    )
