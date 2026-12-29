from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.anchorlock import Anchorlock
from ooxml.models.arc import Arc
from ooxml.models.borderbottom import Borderbottom
from ooxml.models.borderleft import Borderleft
from ooxml.models.borderright import Borderright
from ooxml.models.bordertop import Bordertop
from ooxml.models.callout import Callout
from ooxml.models.client_data import ClientData
from ooxml.models.clippath import Clippath
from ooxml.models.curve import Curve
from ooxml.models.diagram import Diagram
from ooxml.models.extrusion import Extrusion
from ooxml.models.fill_2 import Fill2
from ooxml.models.formulas import Formulas
from ooxml.models.handles import Handles
from ooxml.models.image import Image
from ooxml.models.imagedata import Imagedata
from ooxml.models.line import Line
from ooxml.models.lock import Lock
from ooxml.models.oval import Oval
from ooxml.models.path import Path
from ooxml.models.polyline import Polyline
from ooxml.models.rect import Rect
from ooxml.models.roundrect import Roundrect
from ooxml.models.shadow import Shadow
from ooxml.models.shape import Shape
from ooxml.models.shapetype import Shapetype
from ooxml.models.signatureline import Signatureline
from ooxml.models.skew import Skew
from ooxml.models.st_diagram_layout import StDiagramLayout
from ooxml.models.st_edit_as_2 import StEditAs2
from ooxml.models.st_hr_align import StHrAlign
from ooxml.models.st_inset_mode import StInsetMode
from ooxml.models.st_true_false import StTrueFalse
from ooxml.models.stroke import Stroke
from ooxml.models.textbox import Textbox
from ooxml.models.textdata import Textdata
from ooxml.models.textpath import Textpath
from ooxml.models.wrap import Wrap

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class CtGroup:
    class Meta:
        name = "CT_Group"

    choice: list[
        Path
        | Formulas
        | Handles
        | Fill2
        | Stroke
        | Shadow
        | Textbox
        | Textpath
        | Imagedata
        | Skew
        | Extrusion
        | Callout
        | Lock
        | Clippath
        | Signatureline
        | Wrap
        | Anchorlock
        | Bordertop
        | Borderbottom
        | Borderleft
        | Borderright
        | ClientData
        | Textdata
        | Group
        | Shape
        | Shapetype
        | Arc
        | Curve
        | Image
        | Line
        | Oval
        | Polyline
        | Rect
        | Roundrect
        | Diagram
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "path",
                    "type": Path,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "formulas",
                    "type": Formulas,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "handles",
                    "type": Handles,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "fill",
                    "type": Fill2,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "stroke",
                    "type": Stroke,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "shadow",
                    "type": Shadow,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "textbox",
                    "type": Textbox,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "textpath",
                    "type": Textpath,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "imagedata",
                    "type": Imagedata,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "skew",
                    "type": Skew,
                    "namespace": "urn:schemas-microsoft-com:office:office",
                },
                {
                    "name": "extrusion",
                    "type": Extrusion,
                    "namespace": "urn:schemas-microsoft-com:office:office",
                },
                {
                    "name": "callout",
                    "type": Callout,
                    "namespace": "urn:schemas-microsoft-com:office:office",
                },
                {
                    "name": "lock",
                    "type": Lock,
                    "namespace": "urn:schemas-microsoft-com:office:office",
                },
                {
                    "name": "clippath",
                    "type": Clippath,
                    "namespace": "urn:schemas-microsoft-com:office:office",
                },
                {
                    "name": "signatureline",
                    "type": Signatureline,
                    "namespace": "urn:schemas-microsoft-com:office:office",
                },
                {
                    "name": "wrap",
                    "type": Wrap,
                    "namespace": "urn:schemas-microsoft-com:office:word",
                },
                {
                    "name": "anchorlock",
                    "type": Anchorlock,
                    "namespace": "urn:schemas-microsoft-com:office:word",
                },
                {
                    "name": "bordertop",
                    "type": Bordertop,
                    "namespace": "urn:schemas-microsoft-com:office:word",
                },
                {
                    "name": "borderbottom",
                    "type": Borderbottom,
                    "namespace": "urn:schemas-microsoft-com:office:word",
                },
                {
                    "name": "borderleft",
                    "type": Borderleft,
                    "namespace": "urn:schemas-microsoft-com:office:word",
                },
                {
                    "name": "borderright",
                    "type": Borderright,
                    "namespace": "urn:schemas-microsoft-com:office:word",
                },
                {
                    "name": "ClientData",
                    "type": ClientData,
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "textdata",
                    "type": Textdata,
                    "namespace": "urn:schemas-microsoft-com:office:powerpoint",
                },
                {
                    "name": "group",
                    "type": ForwardRef("Group"),
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "shape",
                    "type": Shape,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "shapetype",
                    "type": Shapetype,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "arc",
                    "type": Arc,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "curve",
                    "type": Curve,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "image",
                    "type": Image,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "line",
                    "type": Line,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "oval",
                    "type": Oval,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "polyline",
                    "type": Polyline,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "rect",
                    "type": Rect,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "roundrect",
                    "type": Roundrect,
                    "namespace": "urn:schemas-microsoft-com:vml",
                },
                {
                    "name": "diagram",
                    "type": Diagram,
                    "namespace": "urn:schemas-microsoft-com:office:office",
                },
            ),
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    style: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    target: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    class_value: str | None = field(
        default=None,
        metadata={
            "name": "class",
            "type": "Attribute",
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    alt: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    coordsize: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    coordorigin: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    wrapcoords: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    print: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    spid: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    oned: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    regroupid: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    doubleclicknotify: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    button: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    userhidden: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    bullet: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    hr: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    hrstd: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    hrnoshade: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    hrpct: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    hralign: StHrAlign = field(
        default=StHrAlign.LEFT,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    allowincell: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    allowoverlap: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    userdrawn: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    bordertopcolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    borderleftcolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    borderbottomcolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    borderrightcolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    dgmlayout: StDiagramLayout | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    dgmnodekind: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    dgmlayoutmru: StDiagramLayout | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    insetmode: StInsetMode = field(
        default=StInsetMode.CUSTOM,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    filled: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fillcolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    editas: StEditAs2 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    tableproperties: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    tablelimits: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )


@dataclass(kw_only=True)
class Group(CtGroup):
    class Meta:
        name = "group"
        namespace = "urn:schemas-microsoft-com:vml"
