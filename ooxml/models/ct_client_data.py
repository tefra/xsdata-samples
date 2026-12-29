from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.st_object_type import StObjectType
from ooxml.models.st_true_false_blank import StTrueFalseBlank

__NAMESPACE__ = "urn:schemas-microsoft-com:office:excel"


@dataclass(kw_only=True)
class CtClientData:
    class Meta:
        name = "CT_ClientData"

    choice: list[
        CtClientData.MoveWithCells
        | CtClientData.SizeWithCells
        | CtClientData.Anchor
        | CtClientData.Locked
        | CtClientData.DefaultSize
        | CtClientData.PrintObject
        | CtClientData.Disabled
        | CtClientData.AutoFill
        | CtClientData.AutoLine
        | CtClientData.AutoPict
        | CtClientData.FmlaMacro
        | CtClientData.TextHalign
        | CtClientData.TextValign
        | CtClientData.LockText
        | CtClientData.JustLastX
        | CtClientData.SecretEdit
        | CtClientData.Default
        | CtClientData.Help
        | CtClientData.Cancel
        | CtClientData.Dismiss
        | CtClientData.Accel
        | CtClientData.Accel2
        | CtClientData.Row
        | CtClientData.Column
        | CtClientData.Visible
        | CtClientData.RowHidden
        | CtClientData.ColHidden
        | CtClientData.Vtedit
        | CtClientData.MultiLine
        | CtClientData.Vscroll
        | CtClientData.ValidIds
        | CtClientData.FmlaRange
        | CtClientData.WidthMin
        | CtClientData.Sel
        | CtClientData.NoThreeD2
        | CtClientData.SelType
        | CtClientData.MultiSel
        | CtClientData.Lct
        | CtClientData.ListItem
        | CtClientData.DropStyle
        | CtClientData.Colored
        | CtClientData.DropLines
        | CtClientData.Checked
        | CtClientData.FmlaLink
        | CtClientData.FmlaPict
        | CtClientData.NoThreeD
        | CtClientData.FirstButton
        | CtClientData.FmlaGroup
        | CtClientData.Val
        | CtClientData.Min
        | CtClientData.Max
        | CtClientData.Inc
        | CtClientData.Page
        | CtClientData.Horiz
        | CtClientData.Dx
        | CtClientData.MapOcx
        | CtClientData.Cf
        | CtClientData.Camera
        | CtClientData.RecalcAlways
        | CtClientData.AutoScale
        | CtClientData.Dde
        | CtClientData.Uiobj
        | CtClientData.ScriptText
        | CtClientData.ScriptExtended
        | CtClientData.ScriptLanguage
        | CtClientData.ScriptLocation
        | CtClientData.FmlaTxbx
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "MoveWithCells",
                    "type": ForwardRef("CtClientData.MoveWithCells"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "SizeWithCells",
                    "type": ForwardRef("CtClientData.SizeWithCells"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Anchor",
                    "type": ForwardRef("CtClientData.Anchor"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Locked",
                    "type": ForwardRef("CtClientData.Locked"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "DefaultSize",
                    "type": ForwardRef("CtClientData.DefaultSize"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "PrintObject",
                    "type": ForwardRef("CtClientData.PrintObject"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Disabled",
                    "type": ForwardRef("CtClientData.Disabled"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "AutoFill",
                    "type": ForwardRef("CtClientData.AutoFill"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "AutoLine",
                    "type": ForwardRef("CtClientData.AutoLine"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "AutoPict",
                    "type": ForwardRef("CtClientData.AutoPict"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "FmlaMacro",
                    "type": ForwardRef("CtClientData.FmlaMacro"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "TextHAlign",
                    "type": ForwardRef("CtClientData.TextHalign"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "TextVAlign",
                    "type": ForwardRef("CtClientData.TextValign"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "LockText",
                    "type": ForwardRef("CtClientData.LockText"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "JustLastX",
                    "type": ForwardRef("CtClientData.JustLastX"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "SecretEdit",
                    "type": ForwardRef("CtClientData.SecretEdit"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Default",
                    "type": ForwardRef("CtClientData.Default"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Help",
                    "type": ForwardRef("CtClientData.Help"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Cancel",
                    "type": ForwardRef("CtClientData.Cancel"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Dismiss",
                    "type": ForwardRef("CtClientData.Dismiss"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Accel",
                    "type": ForwardRef("CtClientData.Accel"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Accel2",
                    "type": ForwardRef("CtClientData.Accel2"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Row",
                    "type": ForwardRef("CtClientData.Row"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Column",
                    "type": ForwardRef("CtClientData.Column"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Visible",
                    "type": ForwardRef("CtClientData.Visible"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "RowHidden",
                    "type": ForwardRef("CtClientData.RowHidden"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "ColHidden",
                    "type": ForwardRef("CtClientData.ColHidden"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "VTEdit",
                    "type": ForwardRef("CtClientData.Vtedit"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "MultiLine",
                    "type": ForwardRef("CtClientData.MultiLine"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "VScroll",
                    "type": ForwardRef("CtClientData.Vscroll"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "ValidIds",
                    "type": ForwardRef("CtClientData.ValidIds"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "FmlaRange",
                    "type": ForwardRef("CtClientData.FmlaRange"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "WidthMin",
                    "type": ForwardRef("CtClientData.WidthMin"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Sel",
                    "type": ForwardRef("CtClientData.Sel"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "NoThreeD2",
                    "type": ForwardRef("CtClientData.NoThreeD2"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "SelType",
                    "type": ForwardRef("CtClientData.SelType"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "MultiSel",
                    "type": ForwardRef("CtClientData.MultiSel"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "LCT",
                    "type": ForwardRef("CtClientData.Lct"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "ListItem",
                    "type": ForwardRef("CtClientData.ListItem"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "DropStyle",
                    "type": ForwardRef("CtClientData.DropStyle"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Colored",
                    "type": ForwardRef("CtClientData.Colored"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "DropLines",
                    "type": ForwardRef("CtClientData.DropLines"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Checked",
                    "type": ForwardRef("CtClientData.Checked"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "FmlaLink",
                    "type": ForwardRef("CtClientData.FmlaLink"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "FmlaPict",
                    "type": ForwardRef("CtClientData.FmlaPict"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "NoThreeD",
                    "type": ForwardRef("CtClientData.NoThreeD"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "FirstButton",
                    "type": ForwardRef("CtClientData.FirstButton"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "FmlaGroup",
                    "type": ForwardRef("CtClientData.FmlaGroup"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Val",
                    "type": ForwardRef("CtClientData.Val"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Min",
                    "type": ForwardRef("CtClientData.Min"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Max",
                    "type": ForwardRef("CtClientData.Max"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Inc",
                    "type": ForwardRef("CtClientData.Inc"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Page",
                    "type": ForwardRef("CtClientData.Page"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Horiz",
                    "type": ForwardRef("CtClientData.Horiz"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Dx",
                    "type": ForwardRef("CtClientData.Dx"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "MapOCX",
                    "type": ForwardRef("CtClientData.MapOcx"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "CF",
                    "type": ForwardRef("CtClientData.Cf"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "Camera",
                    "type": ForwardRef("CtClientData.Camera"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "RecalcAlways",
                    "type": ForwardRef("CtClientData.RecalcAlways"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "AutoScale",
                    "type": ForwardRef("CtClientData.AutoScale"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "DDE",
                    "type": ForwardRef("CtClientData.Dde"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "UIObj",
                    "type": ForwardRef("CtClientData.Uiobj"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "ScriptText",
                    "type": ForwardRef("CtClientData.ScriptText"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "ScriptExtended",
                    "type": ForwardRef("CtClientData.ScriptExtended"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "ScriptLanguage",
                    "type": ForwardRef("CtClientData.ScriptLanguage"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "ScriptLocation",
                    "type": ForwardRef("CtClientData.ScriptLocation"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
                {
                    "name": "FmlaTxbx",
                    "type": ForwardRef("CtClientData.FmlaTxbx"),
                    "namespace": "urn:schemas-microsoft-com:office:excel",
                },
            ),
        },
    )
    object_type: StObjectType = field(
        metadata={
            "name": "ObjectType",
            "type": "Attribute",
        }
    )

    @dataclass(kw_only=True)
    class MoveWithCells:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class SizeWithCells:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class Anchor:
        value: str = field()

    @dataclass(kw_only=True)
    class Locked:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class DefaultSize:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class PrintObject:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class Disabled:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class AutoFill:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class AutoLine:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class AutoPict:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class FmlaMacro:
        value: str = field()

    @dataclass(kw_only=True)
    class TextHalign:
        value: str = field()

    @dataclass(kw_only=True)
    class TextValign:
        value: str = field()

    @dataclass(kw_only=True)
    class LockText:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class JustLastX:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class SecretEdit:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class Default:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class Help:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class Cancel:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class Dismiss:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class Accel:
        value: int = field()

    @dataclass(kw_only=True)
    class Accel2:
        value: int = field()

    @dataclass(kw_only=True)
    class Row:
        value: int = field()

    @dataclass(kw_only=True)
    class Column:
        value: int = field()

    @dataclass(kw_only=True)
    class Visible:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class RowHidden:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class ColHidden:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class Vtedit:
        value: int = field()

    @dataclass(kw_only=True)
    class MultiLine:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class Vscroll:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class ValidIds:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class FmlaRange:
        value: str = field()

    @dataclass(kw_only=True)
    class WidthMin:
        value: int = field()

    @dataclass(kw_only=True)
    class Sel:
        value: int = field()

    @dataclass(kw_only=True)
    class NoThreeD2:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class SelType:
        value: str = field()

    @dataclass(kw_only=True)
    class MultiSel:
        value: str = field()

    @dataclass(kw_only=True)
    class Lct:
        value: str = field()

    @dataclass(kw_only=True)
    class ListItem:
        value: str = field()

    @dataclass(kw_only=True)
    class DropStyle:
        value: str = field()

    @dataclass(kw_only=True)
    class Colored:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class DropLines:
        value: int = field()

    @dataclass(kw_only=True)
    class Checked:
        value: int = field()

    @dataclass(kw_only=True)
    class FmlaLink:
        value: str = field()

    @dataclass(kw_only=True)
    class FmlaPict:
        value: str = field()

    @dataclass(kw_only=True)
    class NoThreeD:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class FirstButton:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class FmlaGroup:
        value: str = field()

    @dataclass(kw_only=True)
    class Val:
        value: int = field()

    @dataclass(kw_only=True)
    class Min:
        value: int = field()

    @dataclass(kw_only=True)
    class Max:
        value: int = field()

    @dataclass(kw_only=True)
    class Inc:
        value: int = field()

    @dataclass(kw_only=True)
    class Page:
        value: int = field()

    @dataclass(kw_only=True)
    class Horiz:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class Dx:
        value: int = field()

    @dataclass(kw_only=True)
    class MapOcx:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class Cf:
        value: str = field()

    @dataclass(kw_only=True)
    class Camera:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class RecalcAlways:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class AutoScale:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class Dde:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class Uiobj:
        value: StTrueFalseBlank = field()

    @dataclass(kw_only=True)
    class ScriptText:
        value: str = field()

    @dataclass(kw_only=True)
    class ScriptExtended:
        value: str = field()

    @dataclass(kw_only=True)
    class ScriptLanguage:
        value: int = field()

    @dataclass(kw_only=True)
    class ScriptLocation:
        value: int = field()

    @dataclass(kw_only=True)
    class FmlaTxbx:
        value: str = field()
