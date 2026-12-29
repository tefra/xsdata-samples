from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .language_use_enumeration import LanguageUseEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LanguageUsageStructure:
    """
    Type describing language usage properties.

    Attributes:
        language: Language whose usage is described.
        language_use: Usages of language supported. Based on UN terms.
    """

    language: str = field(
        metadata={
            "name": "Language",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    language_use: Sequence[LanguageUseEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "LanguageUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
            "required": True,
        },
    )
