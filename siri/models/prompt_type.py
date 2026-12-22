from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.content_type_enumeration import ContentTypeEnumeration
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PromptType(NaturalLanguageStringStructure):
    """
    Allow the addition of attributes in a Prompt to add further details
    about its content.

    There must be only one instantiation of a any given combination between
    contentType and lang (i.e., only one content for a plain text in
    English, one content for plain text in French, one for plain text in
    German, etc.).

    :ivar content_type: Specifies the type of the Prompt, to be used
        when it is not plain text (which is the value per default).
    """

    content_type: ContentTypeEnumeration = field(
        default=ContentTypeEnumeration.TEXT_PLAIN,
        metadata={
            "name": "contentType",
            "type": "Attribute",
        },
    )
