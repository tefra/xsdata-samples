from __future__ import annotations

from dataclasses import dataclass, field

from .data_source_version_structure import DataSourceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DataSource(DataSourceVersionStructure):
    """
    Identifies the system which has produced the data.

    References to a DATA SOURCE are useful in an interoperated computer
    system.

    Attributes:
        id: Identifier of DATA SOURCE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
