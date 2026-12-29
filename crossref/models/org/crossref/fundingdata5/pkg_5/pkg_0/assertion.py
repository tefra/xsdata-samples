from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from crossref.models.org.crossref.fundingdata5.pkg_5.pkg_0.assertion_name import (
    AssertionName,
)
from crossref.models.org.crossref.fundingdata5.pkg_5.pkg_0.assertion_provider import (
    AssertionProvider,
)

__NAMESPACE__ = "http://www.crossref.org/fundingdata5.5.0.xsd"


@dataclass(kw_only=True)
class Assertion:
    """
    Funding data attributes included in assertion are:

    * fundgroup: used to group funding metadata for items with multiple
      funding sources. Required for items with multiple award_number
      assertions, optional for items with a single award_number
    * funder_identifier: funding agency identifier
    * ror: ROR ID of a funder
    * funder_name: name of the funding agency
    * award_number: grant number or other fund identifier
    * grant_doi: awards or grants registered as grant IDs (DOIs)
    """

    class Meta:
        name = "assertion"
        namespace = "http://www.crossref.org/fundingdata5.5.0.xsd"

    provider: AssertionProvider = field(
        default=AssertionProvider.PUBLISHER,
        metadata={
            "type": "Attribute",
        },
    )
    name: AssertionName = field(
        metadata={
            "type": "Attribute",
        }
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "assertion",
                    "type": ForwardRef("Assertion"),
                },
            ),
        },
    )
