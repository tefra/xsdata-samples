from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.relations.intra_work_relation_relationship_type import (
    IntraWorkRelationRelationshipType,
)
from crossref.models.org.crossref.relations.relations_type_atts_identifier_type import (
    RelationsTypeAttsIdentifierType,
)

__NAMESPACE__ = "http://www.crossref.org/relations.xsd"


@dataclass(kw_only=True)
class IntraWorkRelation:
    """
    Attributes:
        relationship_type: Used to define relations between items that
            are essentially the same work but may differ in some way
            that impacts citation, for example a difference in format,
            language, or revision. Assigning different identifers to
            exactly the same item available in one place or as copies in
            multiple places can be problematic and should be avoided.
        identifier_type:
        namespace: An identifier systems may require a namespace that is
            needed in addition to the identifer value to provide
            uniqueness.
        content:
    """

    class Meta:
        name = "intra_work_relation"
        namespace = "http://www.crossref.org/relations.xsd"

    relationship_type: IntraWorkRelationRelationshipType = field(
        metadata={
            "name": "relationship-type",
            "type": "Attribute",
        }
    )
    identifier_type: RelationsTypeAttsIdentifierType = field(
        metadata={
            "name": "identifier-type",
            "type": "Attribute",
        }
    )
    namespace: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "min_length": 4,
            "max_length": 1024,
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )
