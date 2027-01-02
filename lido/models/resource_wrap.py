from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.resource_set_complex_type import ResourceSetComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ResourceWrap:
    """
    - ab: A wrapper for structured information about resources that serve
      as surrogates for an object/work, including digital images, videos or
      audio files that represent it in an online service.
    - ab: Resource Wrapper

    :ivar resource_set: A set of structured information about a resource
        serving as a surrogate for the object/work in focus, such as a
        photograph or a digital image; excluding items that are
        considered object/works in their own right.

        Repeated if there is more than one resource associated with the
        object/work in focus.

        Provides identification of a surrogate of the object/work
        including digital images, slides, transparencies, photographs,
        audio, video and moving images, but excluding items that are
        considered object/works in their own right. For such as
        drawings, prints, paintings or photographs considered art and
        other works that themselves contain representations of other
        works, use <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#relatedWorksWrap">Related Works</ns0:ref> and/or
        <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#subjectWrap">Subjects</ns0:ref>.

        Resource Set
    """

    class Meta:
        name = "resourceWrap"
        namespace = "http://www.lido-schema.org"

    resource_set: list[ResourceWrap.ResourceSet] = field(
        default_factory=list,
        metadata={
            "name": "resourceSet",
            "type": "Element",
        },
    )

    @dataclass(kw_only=True)
    class ResourceSet(ResourceSetComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
