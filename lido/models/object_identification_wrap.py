from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.display_state_edition_wrap import DisplayStateEditionWrap
from lido.models.inscriptions_wrap import InscriptionsWrap
from lido.models.object_description_wrap import ObjectDescriptionWrap
from lido.models.object_materials_tech_wrap import ObjectMaterialsTechWrap
from lido.models.object_measurements_wrap import ObjectMeasurementsWrap
from lido.models.repository_wrap import RepositoryWrap
from lido.models.title_wrap import TitleWrap

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ObjectIdentificationWrap:
    """
    - ab: A wrapper for information that identifies the object or work in
      focus.
    - ab: Object Identification Wrapper
    """

    class Meta:
        name = "objectIdentificationWrap"
        namespace = "http://www.lido-schema.org"

    title_wrap: TitleWrap = field(
        metadata={
            "name": "titleWrap",
            "type": "Element",
        }
    )
    inscriptions_wrap: InscriptionsWrap | None = field(
        default=None,
        metadata={
            "name": "inscriptionsWrap",
            "type": "Element",
        },
    )
    repository_wrap: RepositoryWrap | None = field(
        default=None,
        metadata={
            "name": "repositoryWrap",
            "type": "Element",
        },
    )
    display_state_edition_wrap: DisplayStateEditionWrap | None = field(
        default=None,
        metadata={
            "name": "displayStateEditionWrap",
            "type": "Element",
        },
    )
    object_description_wrap: ObjectDescriptionWrap | None = field(
        default=None,
        metadata={
            "name": "objectDescriptionWrap",
            "type": "Element",
        },
    )
    object_measurements_wrap: ObjectMeasurementsWrap | None = field(
        default=None,
        metadata={
            "name": "objectMeasurementsWrap",
            "type": "Element",
        },
    )
    object_materials_tech_wrap: ObjectMaterialsTechWrap | None = field(
        default=None,
        metadata={
            "name": "objectMaterialsTechWrap",
            "type": "Element",
        },
    )
