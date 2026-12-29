from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.creation_date import (
    CreationDate,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.publication_date import (
    PublicationDate,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.update_date import (
    UpdateDate,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class DatabaseDate:
    """
    Container for key dates in the life of a database or dataset.
    """

    class Meta:
        name = "database_date"
        namespace = "http://www.crossref.org/schema/5.5.0"

    creation_date: CreationDate | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    publication_date: PublicationDate | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    update_date: UpdateDate | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
