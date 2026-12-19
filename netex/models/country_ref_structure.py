from __future__ import annotations

from dataclasses import dataclass, field

from .iana_country_tld_enumeration import IanaCountryTldEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CountryRefStructure:
    value: str = field()
    ref: IanaCountryTldEnumeration | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ref_principality: str | None = field(
        default=None,
        metadata={
            "name": "refPrincipality",
            "type": "Attribute",
        },
    )
