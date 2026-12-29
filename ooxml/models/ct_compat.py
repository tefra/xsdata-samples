from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_compat_setting import CtCompatSetting
from ooxml.models.ct_on_off_2 import CtOnOff2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtCompat:
    class Meta:
        name = "CT_Compat"

    use_single_borderfor_contiguous_cells: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "useSingleBorderforContiguousCells",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    wp_justification: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "wpJustification",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    no_tab_hang_ind: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "noTabHangInd",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    no_leading: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "noLeading",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    space_for_ul: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "spaceForUL",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    no_column_balance: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "noColumnBalance",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    balance_single_byte_double_byte_width: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "balanceSingleByteDoubleByteWidth",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    no_extra_line_spacing: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "noExtraLineSpacing",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_leave_backslash_alone: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotLeaveBackslashAlone",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    ul_trail_space: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "ulTrailSpace",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_expand_shift_return: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotExpandShiftReturn",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    spacing_in_whole_points: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "spacingInWholePoints",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    line_wrap_like_word6: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "lineWrapLikeWord6",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    print_body_text_before_header: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "printBodyTextBeforeHeader",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    print_col_black: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "printColBlack",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    wp_space_width: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "wpSpaceWidth",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    show_breaks_in_frames: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "showBreaksInFrames",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    sub_font_by_size: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "subFontBySize",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    suppress_bottom_spacing: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "suppressBottomSpacing",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    suppress_top_spacing: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "suppressTopSpacing",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    suppress_spacing_at_top_of_page: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "suppressSpacingAtTopOfPage",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    suppress_top_spacing_wp: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "suppressTopSpacingWP",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    suppress_sp_bf_after_pg_brk: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "suppressSpBfAfterPgBrk",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    swap_borders_facing_pages: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "swapBordersFacingPages",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    conv_mail_merge_esc: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "convMailMergeEsc",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    truncate_font_heights_like_wp6: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "truncateFontHeightsLikeWP6",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    mw_small_caps: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "mwSmallCaps",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    use_printer_metrics: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "usePrinterMetrics",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_suppress_paragraph_borders: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotSuppressParagraphBorders",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    wrap_trail_spaces: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "wrapTrailSpaces",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    footnote_layout_like_ww8: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "footnoteLayoutLikeWW8",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    shape_layout_like_ww8: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "shapeLayoutLikeWW8",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    align_tables_row_by_row: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "alignTablesRowByRow",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    forget_last_tab_alignment: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "forgetLastTabAlignment",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    adjust_line_height_in_table: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "adjustLineHeightInTable",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    auto_space_like_word95: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "autoSpaceLikeWord95",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    no_space_raise_lower: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "noSpaceRaiseLower",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_use_htmlparagraph_auto_spacing: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotUseHTMLParagraphAutoSpacing",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    layout_raw_table_width: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "layoutRawTableWidth",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    layout_table_rows_apart: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "layoutTableRowsApart",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    use_word97_line_break_rules: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "useWord97LineBreakRules",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_break_wrapped_tables: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotBreakWrappedTables",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_snap_to_grid_in_cell: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotSnapToGridInCell",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    select_fld_with_first_or_last_char: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "selectFldWithFirstOrLastChar",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    apply_breaking_rules: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "applyBreakingRules",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_wrap_text_with_punct: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotWrapTextWithPunct",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_use_east_asian_break_rules: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotUseEastAsianBreakRules",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    use_word2002_table_style_rules: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "useWord2002TableStyleRules",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    grow_autofit: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "growAutofit",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    use_felayout: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "useFELayout",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    use_normal_style_for_list: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "useNormalStyleForList",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_use_indent_as_numbering_tab_stop: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotUseIndentAsNumberingTabStop",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    use_alt_kinsoku_line_break_rules: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "useAltKinsokuLineBreakRules",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    allow_space_of_same_style_in_table: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "allowSpaceOfSameStyleInTable",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_suppress_indentation: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotSuppressIndentation",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_autofit_constrained_tables: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotAutofitConstrainedTables",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    autofit_to_first_fixed_width_cell: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "autofitToFirstFixedWidthCell",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    underline_tab_in_num_list: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "underlineTabInNumList",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    display_hangul_fixed_width: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "displayHangulFixedWidth",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    split_pg_break_and_para_mark: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "splitPgBreakAndParaMark",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_vert_align_cell_with_sp: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotVertAlignCellWithSp",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_break_constrained_forced_table: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotBreakConstrainedForcedTable",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_vert_align_in_txbx: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotVertAlignInTxbx",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    use_ansi_kerning_pairs: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "useAnsiKerningPairs",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    cached_col_balance: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "cachedColBalance",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    compat_setting: list[CtCompatSetting] = field(
        default_factory=list,
        metadata={
            "name": "compatSetting",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
