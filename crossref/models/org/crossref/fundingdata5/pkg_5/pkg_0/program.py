from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.fundingdata5.pkg_5.pkg_0.assertion import (
    Assertion,
)

__NAMESPACE__ = "http://www.crossref.org/fundingdata5.5.0.xsd"


@dataclass(kw_only=True)
class Program:
    """
    Information about registering funding data is available in our
    documentation:
    https://www.crossref.org/documentation/funder-registry/funding-data-deposits/.
    """

    class Meta:
        name = "program"
        namespace = "http://www.crossref.org/fundingdata5.5.0.xsd"

    assertion: list[Assertion] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    name: str = field(
        init=False,
        default="fundref",
        metadata={
            "type": "Attribute",
        },
    )
