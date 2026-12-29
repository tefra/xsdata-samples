from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.collection import (
    Collection,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.doi import Doi
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.resource import (
    Resource,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.timestamp import (
    Timestamp,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class DoiData:
    """
    The container for elements related directly to a DOI.
    """

    class Meta:
        name = "doi_data"
        namespace = "http://www.crossref.org/schema/5.5.0"

    doi: Doi = field(
        metadata={
            "type": "Element",
        }
    )
    timestamp: Timestamp | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    resource: Resource = field(
        metadata={
            "type": "Element",
        }
    )
    collection: list[Collection] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
