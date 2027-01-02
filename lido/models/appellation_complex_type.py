from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.lang_value import LangValue

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class AppellationComplexType:
    """
    Defines appellation information about an individual entity, for
    instance a name or title, including the preference role, such as
    preferred or alternative.

    :ivar appellation_value: A text element for the name of an
        individual entity, like the title of a work, a proper name of an
        actor, or a place name.

        Repeated to record different sources for multiple appellations.

        - ab: Appellation Value
        - ab: Free text
    :ivar source_appellation:

        - ab: A text element identifying the source of the appellation,
          generally a published source.
        - ab: Source Appellation
        - ab: Free text
    """

    class Meta:
        name = "appellationComplexType"

    appellation_value: list[AppellationComplexType.AppellationValue] = field(
        default_factory=list,
        metadata={
            "name": "appellationValue",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
            "min_occurs": 1,
        },
    )
    source_appellation: list[AppellationComplexType.SourceAppellation] = field(
        default_factory=list,
        metadata={
            "name": "sourceAppellation",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )

    @dataclass(kw_only=True)
    class AppellationValue:
        value: str = field()
        pref: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        lang: str | LangValue | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.w3.org/XML/1998/namespace",
            },
        )
        encodinganalog: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        label: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class SourceAppellation:
        value: str = field()
        lang: str | LangValue | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.w3.org/XML/1998/namespace",
            },
        )
        encodinganalog: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        label: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
