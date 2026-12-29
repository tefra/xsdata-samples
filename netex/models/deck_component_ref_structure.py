from __future__ import annotations

from dataclasses import dataclass

from .onboard_space_ref_structure import OnboardSpaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckComponentRefStructure(OnboardSpaceRefStructure):
    """
    Type for a reference to a DECK COMPONENT.
    """
