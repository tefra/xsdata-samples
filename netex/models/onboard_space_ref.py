from __future__ import annotations

from dataclasses import dataclass

from .onboard_space_ref_structure import OnboardSpaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OnboardSpaceRef(OnboardSpaceRefStructure):
    """
    Reference to an ONBOARD SPACE. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
