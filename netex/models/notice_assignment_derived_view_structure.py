from __future__ import annotations

from dataclasses import dataclass, field

from .derived_view_structure import DerivedViewStructure
from .multilingual_string import MultilingualString
from .notice_ref import NoticeRef
from .private_code import PrivateCode
from .public_code_structure import PublicCodeStructure
from .publicity_channel_enumeration import PublicityChannelEnumeration
from .type_of_notice_ref import TypeOfNoticeRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NoticeAssignmentDerivedViewStructure(DerivedViewStructure):
    """
    Type for NOTICE ASSIGNMENT View.

    Attributes:
        name: Name of ASSIGNMENT.
        notice_ref:
        mark: Mark associated with NOTICE.
        mark_url: URL for image associated with NOTICE.
        publicity_channel: How NOTICE is to be publicised. Default is
            all.
        advertised: Whether NOTICE is advertised to public.
        text: Text content of NOTICE.
        public_code: Alternative code associated with Notice.
        short_code: Alternative short code associated with Notice.
        private_code: DEPRECATED - use privateCodes. -v2.0
        type_of_notice_ref:
        can_be_advertised: Whether NOTICE is advertised to public. This
            may be overridden on an assignment.
        order: Order of Assignment. -v2.0
    """

    class Meta:
        name = "NoticeAssignment_DerivedViewStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    notice_ref: NoticeRef | None = field(
        default=None,
        metadata={
            "name": "NoticeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    mark: str | None = field(
        default=None,
        metadata={
            "name": "Mark",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    mark_url: str | None = field(
        default=None,
        metadata={
            "name": "MarkUrl",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    publicity_channel: PublicityChannelEnumeration | None = field(
        default=None,
        metadata={
            "name": "PublicityChannel",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "all",
        },
    )
    advertised: bool | None = field(
        default=None,
        metadata={
            "name": "Advertised",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    text: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Text",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_code: str | None = field(
        default=None,
        metadata={
            "name": "ShortCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_notice_ref: TypeOfNoticeRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfNoticeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    can_be_advertised: bool | None = field(
        default=None,
        metadata={
            "name": "CanBeAdvertised",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
