from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.component_list import (
    ComponentList,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class SaComponent:
    """
    Container for component metadata if the component is being registered
    after the parent record/DOI is created.
    """

    class Meta:
        name = "sa_component"
        namespace = "http://www.crossref.org/schema/5.5.0"

    component_list: ComponentList = field(
        metadata={
            "type": "Element",
        }
    )
    parent_doi: str = field(
        metadata={
            "type": "Attribute",
            "min_length": 6,
            "max_length": 2048,
        }
    )
