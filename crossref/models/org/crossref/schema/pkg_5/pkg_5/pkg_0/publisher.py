from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.publisher_name import (
    PublisherName,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.publisher_place import (
    PublisherPlace,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Publisher:
    """
    A container for information about the publisher of the item being
    registered.
    """

    class Meta:
        name = "publisher"
        namespace = "http://www.crossref.org/schema/5.5.0"

    publisher_name: PublisherName = field(
        metadata={
            "type": "Element",
        }
    )
    publisher_place: PublisherPlace | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
