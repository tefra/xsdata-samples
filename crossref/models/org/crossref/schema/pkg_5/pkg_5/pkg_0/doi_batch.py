from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.body import Body
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.head import Head

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class DoiBatch:
    """
    Top level element for a metadata record submission.

    This element indicates the start and end of the XML file. The version
    number is fixed to the version of the schema.
    """

    class Meta:
        name = "doi_batch"
        namespace = "http://www.crossref.org/schema/5.5.0"

    head: Head = field(
        metadata={
            "type": "Element",
        }
    )
    body: Body = field(
        metadata={
            "type": "Element",
        }
    )
    version: str = field(
        init=False,
        default="5.5.0",
        metadata={
            "type": "Attribute",
        },
    )
