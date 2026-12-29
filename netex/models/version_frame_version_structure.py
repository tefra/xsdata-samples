from __future__ import annotations

from dataclasses import dataclass, field

from .codespaces_rel_structure import CodespacesRelStructure
from .entity_in_version_structure import (
    DataManagedObjectStructure,
    ValidityConditionsRelStructure,
)
from .layer_refs_rel_structure import LayerRefsRelStructure
from .multilingual_string import MultilingualString
from .traces_rel_structure import TracesRelStructure
from .type_of_frame_ref import TypeOfFrameRef
from .version_frame_defaults_structure import VersionFrameDefaultsStructure
from .version_frame_refs_rel_structure import VersionFrameRefsRelStructure
from .version_ref_structure import VersionRefStructure
from .versions_rel_structure import VersionsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VersionFrameVersionStructure(DataManagedObjectStructure):
    """
    Type for a VERSION FRAME.

    Attributes:
        name: Name of VERSION FRAME.
        description: Description of VERSION FRAME.
        type_of_frame_ref: Reference to a TYPE OF VERSION FRAME.
        baseline_version_frame_ref: DEPRECATED: Prerequisite Baseline
            VERSION FRAME that all objects in this VERSION require.
            -v2.0
        codespaces: CODE SPACES used in this frame. Normally there will
            be at least one. A default may be specified in the Frame
            defaults.
        frame_defaults: Default values to use on elements in the frame
            that do not explicitly state a value.
        versions: DEPRECATED: Formal definitions of VERSIONs included in
            frame. -v2.0
        prerequisites: Prerequisite VERSION FRAMEs containing elements
            that this frame depends on. +v1.1
        traces: TRACEs recording changes to ENTITIES in FRAME.
        content_validity_conditions: Common VALIDITY CONDITIONs used by
            elements in frame.
        layers: layers included in frame
    """

    class Meta:
        name = "VersionFrame_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_frame_ref: TypeOfFrameRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfFrameRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    baseline_version_frame_ref: VersionRefStructure | None = field(
        default=None,
        metadata={
            "name": "BaselineVersionFrameRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    codespaces: CodespacesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    frame_defaults: VersionFrameDefaultsStructure | None = field(
        default=None,
        metadata={
            "name": "FrameDefaults",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    versions: VersionsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    prerequisites: VersionFrameRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    traces: TracesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    content_validity_conditions: ValidityConditionsRelStructure | None = field(
        default=None,
        metadata={
            "name": "contentValidityConditions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    layers: LayerRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
