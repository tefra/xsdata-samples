from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .postal_address_version_structure import PostalAddressVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransportOrganisationGroupAddress(PostalAddressVersionStructure):
    """
    Attributes:
        members: POINTs in GROUP OF POINTs.
        key_list: A list of alternative Key values for an element.
        private_codes: A list of private codes that uniquely identify
            the element. May be used for inter-operating with other
            (legacy) systems. +v2.0
        extensions:
        branding_ref:
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
    """

    class Meta:
        global_type = False

    members: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    key_list: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    private_codes: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    extensions: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    branding_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    validity_conditions_or_valid_between: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    alternative_texts: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
