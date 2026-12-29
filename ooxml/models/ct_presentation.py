from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_custom_show_list import CtCustomShowList
from ooxml.models.ct_customer_data_list import CtCustomerDataList
from ooxml.models.ct_embedded_font_list import CtEmbeddedFontList
from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.ct_handout_master_id_list import CtHandoutMasterIdList
from ooxml.models.ct_kinsoku_2 import CtKinsoku2
from ooxml.models.ct_modify_verifier import CtModifyVerifier
from ooxml.models.ct_notes_master_id_list import CtNotesMasterIdList
from ooxml.models.ct_photo_album import CtPhotoAlbum
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_slide_id_list import CtSlideIdList
from ooxml.models.ct_slide_master_id_list import CtSlideMasterIdList
from ooxml.models.ct_slide_size import CtSlideSize
from ooxml.models.ct_smart_tags_1 import CtSmartTags1
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.st_conformance_class import StConformanceClass

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtPresentation:
    class Meta:
        name = "CT_Presentation"

    sld_master_id_lst: CtSlideMasterIdList | None = field(
        default=None,
        metadata={
            "name": "sldMasterIdLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    notes_master_id_lst: CtNotesMasterIdList | None = field(
        default=None,
        metadata={
            "name": "notesMasterIdLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    handout_master_id_lst: CtHandoutMasterIdList | None = field(
        default=None,
        metadata={
            "name": "handoutMasterIdLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    sld_id_lst: CtSlideIdList | None = field(
        default=None,
        metadata={
            "name": "sldIdLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    sld_sz: CtSlideSize | None = field(
        default=None,
        metadata={
            "name": "sldSz",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    notes_sz: CtPositiveSize2D = field(
        metadata={
            "name": "notesSz",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    smart_tags: CtSmartTags1 | None = field(
        default=None,
        metadata={
            "name": "smartTags",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    embedded_font_lst: CtEmbeddedFontList | None = field(
        default=None,
        metadata={
            "name": "embeddedFontLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    cust_show_lst: CtCustomShowList | None = field(
        default=None,
        metadata={
            "name": "custShowLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    photo_album: CtPhotoAlbum | None = field(
        default=None,
        metadata={
            "name": "photoAlbum",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    cust_data_lst: CtCustomerDataList | None = field(
        default=None,
        metadata={
            "name": "custDataLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    kinsoku: CtKinsoku2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    default_text_style: CtTextListStyle | None = field(
        default=None,
        metadata={
            "name": "defaultTextStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    modify_verifier: CtModifyVerifier | None = field(
        default=None,
        metadata={
            "name": "modifyVerifier",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    server_zoom: int | str = field(
        default="50%",
        metadata={
            "name": "serverZoom",
            "type": "Attribute",
        },
    )
    first_slide_num: int = field(
        default=1,
        metadata={
            "name": "firstSlideNum",
            "type": "Attribute",
        },
    )
    show_special_pls_on_title_sld: bool = field(
        default=True,
        metadata={
            "name": "showSpecialPlsOnTitleSld",
            "type": "Attribute",
        },
    )
    rtl: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    remove_personal_info_on_save: bool = field(
        default=False,
        metadata={
            "name": "removePersonalInfoOnSave",
            "type": "Attribute",
        },
    )
    compat_mode: bool = field(
        default=False,
        metadata={
            "name": "compatMode",
            "type": "Attribute",
        },
    )
    strict_first_and_last_chars: bool = field(
        default=True,
        metadata={
            "name": "strictFirstAndLastChars",
            "type": "Attribute",
        },
    )
    embed_true_type_fonts: bool = field(
        default=False,
        metadata={
            "name": "embedTrueTypeFonts",
            "type": "Attribute",
        },
    )
    save_subset_fonts: bool = field(
        default=False,
        metadata={
            "name": "saveSubsetFonts",
            "type": "Attribute",
        },
    )
    auto_compress_pictures: bool = field(
        default=True,
        metadata={
            "name": "autoCompressPictures",
            "type": "Attribute",
        },
    )
    bookmark_id_seed: int = field(
        default=1,
        metadata={
            "name": "bookmarkIdSeed",
            "type": "Attribute",
            "min_inclusive": 1,
            "max_exclusive": 2147483648,
        },
    )
    conformance: StConformanceClass | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
