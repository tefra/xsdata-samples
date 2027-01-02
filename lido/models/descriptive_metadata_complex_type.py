from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.event_wrap import EventWrap
from lido.models.lang_value import LangValue
from lido.models.object_classification_wrap import ObjectClassificationWrap
from lido.models.object_identification_wrap import ObjectIdentificationWrap
from lido.models.object_relation_wrap import ObjectRelationWrap

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class DescriptiveMetadataComplexType:
    """
    Defines the descriptive metadata for an object/work record.

    :ivar object_classification_wrap: A wrapper for classification
        statements about the object/work in focus, including object/work
        type and classification.
    :ivar object_identification_wrap:
    :ivar event_wrap:
    :ivar object_relation_wrap:
    :ivar lang:
    """

    class Meta:
        name = "descriptiveMetadataComplexType"

    object_classification_wrap: ObjectClassificationWrap = field(
        metadata={
            "name": "objectClassificationWrap",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        }
    )
    object_identification_wrap: ObjectIdentificationWrap = field(
        metadata={
            "name": "objectIdentificationWrap",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        }
    )
    event_wrap: EventWrap | None = field(
        default=None,
        metadata={
            "name": "eventWrap",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    object_relation_wrap: ObjectRelationWrap | None = field(
        default=None,
        metadata={
            "name": "objectRelationWrap",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    lang: str | LangValue = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        }
    )
