from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.description import (
    Description,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.version import (
    Version,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class VersionInfo:
    class Meta:
        name = "version_info"
        namespace = "http://www.crossref.org/schema/5.5.0"

    version: Version = field(
        metadata={
            "type": "Element",
        }
    )
    description: list[Description] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
