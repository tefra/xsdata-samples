from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_captions import CtCaptions
from ooxml.models.ct_character_spacing import CtCharacterSpacing
from ooxml.models.ct_color_scheme_mapping import CtColorSchemeMapping
from ooxml.models.ct_compat import CtCompat
from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_decimal_number_or_precent import CtDecimalNumberOrPrecent
from ooxml.models.ct_doc_protect import CtDocProtect
from ooxml.models.ct_doc_rsids import CtDocRsids
from ooxml.models.ct_doc_type import CtDocType
from ooxml.models.ct_doc_vars import CtDocVars
from ooxml.models.ct_edn_doc_props import CtEdnDocProps
from ooxml.models.ct_empty_1 import CtEmpty1
from ooxml.models.ct_ftn_doc_props import CtFtnDocProps
from ooxml.models.ct_kinsoku_1 import CtKinsoku1
from ooxml.models.ct_language import CtLanguage
from ooxml.models.ct_mail_merge import CtMailMerge
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_proof import CtProof
from ooxml.models.ct_reading_mode_ink_lock_down import CtReadingModeInkLockDown
from ooxml.models.ct_rel_2 import CtRel2
from ooxml.models.ct_save_through_xslt import CtSaveThroughXslt
from ooxml.models.ct_shape_defaults_1 import CtShapeDefaults1
from ooxml.models.ct_smart_tag_type_1 import CtSmartTagType1
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ct_style_pane_filter import CtStylePaneFilter
from ooxml.models.ct_style_sort import CtStyleSort
from ooxml.models.ct_track_changes_view import CtTrackChangesView
from ooxml.models.ct_twips_measure_2 import CtTwipsMeasure2
from ooxml.models.ct_view import CtView
from ooxml.models.ct_write_protection import CtWriteProtection
from ooxml.models.ct_writing_style import CtWritingStyle
from ooxml.models.ct_zoom import CtZoom
from ooxml.models.math_pr import MathPr
from ooxml.models.schema_library import SchemaLibrary

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtSettings:
    class Meta:
        name = "CT_Settings"

    write_protection: CtWriteProtection | None = field(
        default=None,
        metadata={
            "name": "writeProtection",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    view: CtView | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    zoom: CtZoom | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    remove_personal_information: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "removePersonalInformation",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    remove_date_and_time: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "removeDateAndTime",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_display_page_boundaries: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotDisplayPageBoundaries",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    display_background_shape: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "displayBackgroundShape",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    print_post_script_over_text: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "printPostScriptOverText",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    print_fractional_character_width: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "printFractionalCharacterWidth",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    print_forms_data: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "printFormsData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    embed_true_type_fonts: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "embedTrueTypeFonts",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    embed_system_fonts: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "embedSystemFonts",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    save_subset_fonts: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "saveSubsetFonts",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    save_forms_data: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "saveFormsData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    mirror_margins: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "mirrorMargins",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    align_borders_and_edges: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "alignBordersAndEdges",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    borders_do_not_surround_header: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "bordersDoNotSurroundHeader",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    borders_do_not_surround_footer: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "bordersDoNotSurroundFooter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    gutter_at_top: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "gutterAtTop",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    hide_spelling_errors: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "hideSpellingErrors",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    hide_grammatical_errors: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "hideGrammaticalErrors",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    active_writing_style: list[CtWritingStyle] = field(
        default_factory=list,
        metadata={
            "name": "activeWritingStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    proof_state: CtProof | None = field(
        default=None,
        metadata={
            "name": "proofState",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    forms_design: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "formsDesign",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    attached_template: CtRel2 | None = field(
        default=None,
        metadata={
            "name": "attachedTemplate",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    link_styles: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "linkStyles",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    style_pane_format_filter: CtStylePaneFilter | None = field(
        default=None,
        metadata={
            "name": "stylePaneFormatFilter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    style_pane_sort_method: CtStyleSort | None = field(
        default=None,
        metadata={
            "name": "stylePaneSortMethod",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    document_type: CtDocType | None = field(
        default=None,
        metadata={
            "name": "documentType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    mail_merge: CtMailMerge | None = field(
        default=None,
        metadata={
            "name": "mailMerge",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    revision_view: CtTrackChangesView | None = field(
        default=None,
        metadata={
            "name": "revisionView",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    track_revisions: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "trackRevisions",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_track_moves: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotTrackMoves",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_track_formatting: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotTrackFormatting",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    document_protection: CtDocProtect | None = field(
        default=None,
        metadata={
            "name": "documentProtection",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    auto_format_override: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "autoFormatOverride",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    style_lock_theme: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "styleLockTheme",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    style_lock_qfset: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "styleLockQFSet",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    default_tab_stop: CtTwipsMeasure2 | None = field(
        default=None,
        metadata={
            "name": "defaultTabStop",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    auto_hyphenation: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "autoHyphenation",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    consecutive_hyphen_limit: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "consecutiveHyphenLimit",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    hyphenation_zone: CtTwipsMeasure2 | None = field(
        default=None,
        metadata={
            "name": "hyphenationZone",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_hyphenate_caps: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotHyphenateCaps",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    show_envelope: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "showEnvelope",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    summary_length: CtDecimalNumberOrPrecent | None = field(
        default=None,
        metadata={
            "name": "summaryLength",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    click_and_type_style: CtString2 | None = field(
        default=None,
        metadata={
            "name": "clickAndTypeStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    default_table_style: CtString2 | None = field(
        default=None,
        metadata={
            "name": "defaultTableStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    even_and_odd_headers: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "evenAndOddHeaders",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    book_fold_rev_printing: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "bookFoldRevPrinting",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    book_fold_printing: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "bookFoldPrinting",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    book_fold_printing_sheets: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "bookFoldPrintingSheets",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    drawing_grid_horizontal_spacing: CtTwipsMeasure2 | None = field(
        default=None,
        metadata={
            "name": "drawingGridHorizontalSpacing",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    drawing_grid_vertical_spacing: CtTwipsMeasure2 | None = field(
        default=None,
        metadata={
            "name": "drawingGridVerticalSpacing",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    display_horizontal_drawing_grid_every: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "displayHorizontalDrawingGridEvery",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    display_vertical_drawing_grid_every: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "displayVerticalDrawingGridEvery",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_use_margins_for_drawing_grid_origin: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotUseMarginsForDrawingGridOrigin",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    drawing_grid_horizontal_origin: CtTwipsMeasure2 | None = field(
        default=None,
        metadata={
            "name": "drawingGridHorizontalOrigin",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    drawing_grid_vertical_origin: CtTwipsMeasure2 | None = field(
        default=None,
        metadata={
            "name": "drawingGridVerticalOrigin",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_shade_form_data: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotShadeFormData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    no_punctuation_kerning: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "noPunctuationKerning",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    character_spacing_control: CtCharacterSpacing | None = field(
        default=None,
        metadata={
            "name": "characterSpacingControl",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    print_two_on_one: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "printTwoOnOne",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    strict_first_and_last_chars: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "strictFirstAndLastChars",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    no_line_breaks_after: CtKinsoku1 | None = field(
        default=None,
        metadata={
            "name": "noLineBreaksAfter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    no_line_breaks_before: CtKinsoku1 | None = field(
        default=None,
        metadata={
            "name": "noLineBreaksBefore",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    save_preview_picture: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "savePreviewPicture",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_validate_against_schema: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotValidateAgainstSchema",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    save_invalid_xml: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "saveInvalidXml",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    ignore_mixed_content: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "ignoreMixedContent",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    always_show_placeholder_text: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "alwaysShowPlaceholderText",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_demarcate_invalid_xml: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotDemarcateInvalidXml",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    save_xml_data_only: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "saveXmlDataOnly",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    use_xsltwhen_saving: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "useXSLTWhenSaving",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    save_through_xslt: CtSaveThroughXslt | None = field(
        default=None,
        metadata={
            "name": "saveThroughXslt",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    show_xmltags: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "showXMLTags",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    always_merge_empty_namespace: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "alwaysMergeEmptyNamespace",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    update_fields: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "updateFields",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    hdr_shape_defaults: CtShapeDefaults1 | None = field(
        default=None,
        metadata={
            "name": "hdrShapeDefaults",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    footnote_pr: CtFtnDocProps | None = field(
        default=None,
        metadata={
            "name": "footnotePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    endnote_pr: CtEdnDocProps | None = field(
        default=None,
        metadata={
            "name": "endnotePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    compat: CtCompat | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    doc_vars: CtDocVars | None = field(
        default=None,
        metadata={
            "name": "docVars",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    rsids: CtDocRsids | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    math_pr: MathPr | None = field(
        default=None,
        metadata={
            "name": "mathPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    attached_schema: list[CtString2] = field(
        default_factory=list,
        metadata={
            "name": "attachedSchema",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    theme_font_lang: CtLanguage | None = field(
        default=None,
        metadata={
            "name": "themeFontLang",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    clr_scheme_mapping: CtColorSchemeMapping | None = field(
        default=None,
        metadata={
            "name": "clrSchemeMapping",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_include_subdocs_in_stats: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotIncludeSubdocsInStats",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_auto_compress_pictures: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotAutoCompressPictures",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    force_upgrade: CtEmpty1 | None = field(
        default=None,
        metadata={
            "name": "forceUpgrade",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    captions: CtCaptions | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    read_mode_ink_lock_down: CtReadingModeInkLockDown | None = field(
        default=None,
        metadata={
            "name": "readModeInkLockDown",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    smart_tag_type: list[CtSmartTagType1] = field(
        default_factory=list,
        metadata={
            "name": "smartTagType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    schema_library: SchemaLibrary | None = field(
        default=None,
        metadata={
            "name": "schemaLibrary",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/schemaLibrary/2006/main",
        },
    )
    shape_defaults: CtShapeDefaults1 | None = field(
        default=None,
        metadata={
            "name": "shapeDefaults",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_embed_smart_tags: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotEmbedSmartTags",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    decimal_symbol: CtString2 | None = field(
        default=None,
        metadata={
            "name": "decimalSymbol",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    list_separator: CtString2 | None = field(
        default=None,
        metadata={
            "name": "listSeparator",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
