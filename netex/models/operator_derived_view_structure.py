from __future__ import annotations

from dataclasses import dataclass, field

from .alternative_names_rel_structure import AlternativeNamesRelStructure
from .derived_view_structure import DerivedViewStructure
from .multilingual_string import MultilingualString
from .operator_ref import OperatorRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OperatorDerivedViewStructure(DerivedViewStructure):
    """
    Type for an OPERATOR VIEW.

    Attributes:
        operator_ref:
        name: The name of the ORGANISATION.
        short_name: A short name of the ORGANISATION.
        legal_name: The legal name of the ORGANISATION, if different
            from Name.
        trading_name: The Trading name of the ORGANISATION given to the
            Public - If different from Name or Legal Name.
        alternative_names: Alternativie names for ORGANISATION.
    """

    class Meta:
        name = "Operator_DerivedViewStructure"

    operator_ref: OperatorRef | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    legal_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "LegalName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    trading_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "TradingName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    alternative_names: AlternativeNamesRelStructure | None = field(
        default=None,
        metadata={
            "name": "alternativeNames",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
