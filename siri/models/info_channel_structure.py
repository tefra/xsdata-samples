from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class InfoChannelStructure:
    """
    Type for Info Channels description.

    :ivar info_channel_code: Identifier of classification.
    :ivar name: Name of Info Channel.
    :ivar icon: Icon associated with Info Channel.
    """

    info_channel_code: str = field(
        metadata={
            "name": "InfoChannelCode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    name: NaturalLanguageStringStructure = field(
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    icon: str = field(
        metadata={
            "name": "Icon",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
