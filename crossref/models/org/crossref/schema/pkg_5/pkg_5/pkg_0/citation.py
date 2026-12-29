from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.citation_key_atts_type import (
    CitationKeyAttsType,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.citation_t import (
    CitationT,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Citation(CitationT):
    """
    citation is used to deposit each reference in the reference list of the
    item for which the DOI is being deposited.

    For details see:
    https://www.crossref.org/education/metadata-stewardship/maintaining-your-metadata/add-references/.
    """

    class Meta:
        name = "citation"
        namespace = "http://www.crossref.org/schema/5.5.0"

    type_value: CitationKeyAttsType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    key: str = field(
        metadata={
            "type": "Attribute",
            "min_length": 1,
            "max_length": 128,
            "white_space": "collapse",
        }
    )
