from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.anchorlock import Anchorlock
from ooxml.models.borderbottom import Borderbottom
from ooxml.models.borderleft import Borderleft
from ooxml.models.borderright import Borderright
from ooxml.models.bordertop import Bordertop
from ooxml.models.callout import Callout
from ooxml.models.client_data import ClientData
from ooxml.models.clippath import Clippath
from ooxml.models.equationxml import Equationxml
from ooxml.models.extrusion import Extrusion
from ooxml.models.fill_2 import Fill2
from ooxml.models.formulas import Formulas
from ooxml.models.handles import Handles
from ooxml.models.imagedata import Imagedata
from ooxml.models.ink import Ink
from ooxml.models.iscomment import Iscomment
from ooxml.models.lock import Lock
from ooxml.models.path import Path
from ooxml.models.shadow import Shadow
from ooxml.models.signatureline import Signatureline
from ooxml.models.skew import Skew
from ooxml.models.st_bwmode import StBwmode
from ooxml.models.st_connector_type import StConnectorType
from ooxml.models.st_diagram_layout import StDiagramLayout
from ooxml.models.st_hr_align import StHrAlign
from ooxml.models.st_inset_mode import StInsetMode
from ooxml.models.st_true_false import StTrueFalse
from ooxml.models.st_true_false_blank import StTrueFalseBlank
from ooxml.models.stroke import Stroke
from ooxml.models.textbox import Textbox
from ooxml.models.textdata import Textdata
from ooxml.models.textpath import Textpath
from ooxml.models.wrap import Wrap

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class CtShape6:
    class Meta:
        name = "CT_Shape"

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
        | Ink
        | Iscomment
        | Equationxml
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
                    "name": "ink",
                    "type": Ink,
                    "namespace": "urn:schemas-microsoft-com:office:office",
                },
                {
                    "name": "iscomment",
                    "type": Iscomment,
                    "namespace": "urn:schemas-microsoft-com:office:powerpoint",
                },
                {
                    "name": "equationxml",
                    "type": Equationxml,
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
    chromakey: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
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
    opacity: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    stroked: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    strokecolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    strokeweight: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    insetpen: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    spt: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    connectortype: StConnectorType = field(
        default=StConnectorType.STRAIGHT,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    bwmode: StBwmode | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    bwpure: StBwmode | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    bwnormal: StBwmode | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    forcedash: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    oleicon: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    ole: StTrueFalseBlank | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    preferrelative: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    cliptowrap: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    clip: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    adj: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    path_attribute: str | None = field(
        default=None,
        metadata={
            "name": "path",
            "type": "Attribute",
        },
    )
    gfxdata: bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
            "format": "base64",
        },
    )
    equationxml_attribute: str | None = field(
        default=None,
        metadata={
            "name": "equationxml",
            "type": "Attribute",
        },
    )
