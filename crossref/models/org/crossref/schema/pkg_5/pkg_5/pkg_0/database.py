from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.component_list import (
    ComponentList,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.database_metadata import (
    DatabaseMetadata,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.dataset import (
    Dataset,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Database:
    """
    database is the top level element for deposit of metadata about one or
    more datasets or records in a database.
    """

    class Meta:
        name = "database"
        namespace = "http://www.crossref.org/schema/5.5.0"

    database_metadata: DatabaseMetadata = field(
        metadata={
            "type": "Element",
        }
    )
    dataset: list[Dataset] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    component_list: ComponentList | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
