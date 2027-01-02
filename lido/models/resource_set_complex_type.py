from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.concept_complex_type import ConceptComplexType
from lido.models.date_set_complex_type import DateSetComplexType
from lido.models.identifier_complex_type import IdentifierComplexType
from lido.models.legal_body_ref_complex_type import LegalBodyRefComplexType
from lido.models.measurements_set_complex_type import (
    MeasurementsSetComplexType,
)
from lido.models.rights_complex_type import RightsComplexType
from lido.models.text_complex_type import TextComplexType
from lido.models.web_resource_complex_type import WebResourceComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ResourceSetComplexType:
    """
    Defines sets of resource information.

    :ivar resource_id:

        - ab: The unique numeric or alphanumeric identification of the
          original (digital or analogue) resource.
        - ab: Resource Identification Number
    :ivar resource_representation: A set of structured information about
        the digital representation of a resource for online
        presentation.

        Repeated for variants representing the same resource, such as
        different sizes of the same image, or a thumbnail representing
        an audio or video file and the digital audio or video file
        itself.

        Resource Representation
    :ivar resource_type:

        - ab: An index element for the generic kind of the resource that
          serves as a surrogate of the object/work in focus. Examples
          may include photographs, digital images, or video recordings.
        - ab: Resource Type
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#resourceType">Resource
        Type</ns0:ref>
    :ivar resource_rel_type:

        - ab: The relationship of the resource to the object/work being
          described.
        - ab: Resource Relationship Type
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#resourceType">Resource
        Type</ns0:ref>
    :ivar resource_perspective:

        - ab: An index element that characterizes the view in terms of
          vantage point, perspective, or lighting effects.
        - ab: Resource Perspective
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#resourcePerspective">Resource
        Perspective</ns0:ref>
    :ivar resource_description:

        - ab: A text element for the description of the spatial,
          chronological, or contextual aspects of the object/work as
          captured in the resource in focus.
        - ab: Resource Description
        - ab: Free text
    :ivar resource_date_taken: A wrapper for a date or range of dates
        associated with the creation or production of the original
        resource, for instance an image or a recording.

        Note that this date is not necessarily the same as the date of
        production of the digital resource.

        - ab: This is not necessarily the same as the date of production
          of the digital resource (e.g. a digitization of a negative is
          usually made years after the image was captured on film).
          Format will vary depending upon implementation.
        - ab: Resource Date Taken
    :ivar resource_source: A set of elements identifying the actor from
        which the image or other resource was obtained.

        Used when the source differs from the source named in <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#recordSource">Record Source</ns0:ref>.

        - ab: Resource Source
        - ab: Controlled terminology
    :ivar rights_resource:

        - ab: A set of structured information about rights regarding the
          image or other resource. Applicable if the holder of the
          reproduction rights for the resource differs from the holder
          of rights for the object/work.
        - ab: Rights Resource
    """

    class Meta:
        name = "resourceSetComplexType"

    resource_id: list[IdentifierComplexType] = field(
        default_factory=list,
        metadata={
            "name": "resourceID",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    resource_representation: list[
        ResourceSetComplexType.ResourceRepresentation
    ] = field(
        default_factory=list,
        metadata={
            "name": "resourceRepresentation",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    resource_type: ConceptComplexType | None = field(
        default=None,
        metadata={
            "name": "resourceType",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    resource_rel_type: list[ConceptComplexType] = field(
        default_factory=list,
        metadata={
            "name": "resourceRelType",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    resource_perspective: list[ConceptComplexType] = field(
        default_factory=list,
        metadata={
            "name": "resourcePerspective",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    resource_description: list[ResourceSetComplexType.ResourceDescription] = (
        field(
            default_factory=list,
            metadata={
                "name": "resourceDescription",
                "type": "Element",
                "namespace": "http://www.lido-schema.org",
            },
        )
    )
    resource_date_taken: DateSetComplexType | None = field(
        default=None,
        metadata={
            "name": "resourceDateTaken",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    resource_source: list[ResourceSetComplexType.ResourceSource] = field(
        default_factory=list,
        metadata={
            "name": "resourceSource",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    rights_resource: list[ResourceSetComplexType.RightsResource] = field(
        default_factory=list,
        metadata={
            "name": "rightsResource",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )

    @dataclass(kw_only=True)
    class ResourceRepresentation:
        """
        :ivar link_resource:

            - ab: A text element providing a reference to the resource
              in the worldwide web environment, usually a stable
              URI/URL.
            - ab: Link Resource
            - ab: Free text
        :ivar resource_measurements_set:

            - ab: A set about any technical measurement information
              needed for online presentation of the resource.
            - ab: Resource Measurements Set
        :ivar type_value: An attribute for the kind of representation of
            a resource.

            Examples include placeholder, preview text, or provided
            image.

            Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#resourceRepresentation_type">Type
            of Resource Representation</ns0:ref>
        """

        link_resource: ResourceSetComplexType.ResourceRepresentation.LinkResource = field(
            metadata={
                "name": "linkResource",
                "type": "Element",
                "namespace": "http://www.lido-schema.org",
            }
        )
        resource_measurements_set: list[MeasurementsSetComplexType] = field(
            default_factory=list,
            metadata={
                "name": "resourceMeasurementsSet",
                "type": "Element",
                "namespace": "http://www.lido-schema.org",
            },
        )
        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

        @dataclass(kw_only=True)
        class LinkResource(WebResourceComplexType):
            """
            :ivar codec_resource:

                - ab: An attribute indicating the codec required for
                  rendering the resource.
                - ab: Free text

                General recommendations for <ns0:ref
                xmlns:ns0="http://www.tei-c.org/ns/1.0"
                target="../../documents/terminology-recommendation.html#codecResource">codec
                resource</ns0:ref>
            """

            codec_resource: str | None = field(
                default=None,
                metadata={
                    "name": "codecResource",
                    "type": "Attribute",
                    "namespace": "http://www.lido-schema.org",
                },
            )

    @dataclass(kw_only=True)
    class ResourceDescription(TextComplexType):
        """
        :ivar type_value: An attribute for the kind of description of a
            resource.

            Note that this type attribute is primarily intended for use
            in application profiles.

            - ab: Controlled terminology
            - ab: To be determined by application profiles.
        :ivar sortorder:
        """

        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class ResourceSource(LegalBodyRefComplexType):
        """
        :ivar type_value: An attribute for the kind of source of a
            resource.

            Note that this type attribute is primarily intended for use
            in application profiles.

            - ab: Controlled terminology
            - ab: To be determined by application profiles.
        :ivar sortorder:
        """

        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class RightsResource(RightsComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
