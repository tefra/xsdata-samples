from __future__ import annotations

from dataclasses import dataclass

from .general_frame_member_ref_structure import GeneralFrameMemberRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeneralFrameMemberRef(GeneralFrameMemberRefStructure):
    """
    Reference to a GENERAL FRAME MEMBER.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
