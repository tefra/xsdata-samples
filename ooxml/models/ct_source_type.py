from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_author_type import CtAuthorType
from ooxml.models.st_source_type_1 import StSourceType1

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
)


@dataclass(kw_only=True)
class CtSourceType:
    class Meta:
        name = "CT_SourceType"

    choice: list[
        CtSourceType.AbbreviatedCaseNumber
        | CtSourceType.AlbumTitle
        | CtAuthorType
        | CtSourceType.BookTitle
        | CtSourceType.Broadcaster
        | CtSourceType.BroadcastTitle
        | CtSourceType.CaseNumber
        | CtSourceType.ChapterNumber
        | CtSourceType.City
        | CtSourceType.Comments
        | CtSourceType.ConferenceName
        | CtSourceType.CountryRegion
        | CtSourceType.Court
        | CtSourceType.Day
        | CtSourceType.DayAccessed
        | CtSourceType.Department
        | CtSourceType.Distributor
        | CtSourceType.Edition
        | CtSourceType.Guid
        | CtSourceType.Institution
        | CtSourceType.InternetSiteTitle
        | CtSourceType.Issue
        | CtSourceType.JournalName
        | CtSourceType.Lcid
        | CtSourceType.Medium
        | CtSourceType.Month
        | CtSourceType.MonthAccessed
        | CtSourceType.NumberVolumes
        | CtSourceType.Pages
        | CtSourceType.PatentNumber
        | CtSourceType.PeriodicalTitle
        | CtSourceType.ProductionCompany
        | CtSourceType.PublicationTitle
        | CtSourceType.Publisher
        | CtSourceType.RecordingNumber
        | CtSourceType.RefOrder
        | CtSourceType.Reporter
        | StSourceType1
        | CtSourceType.ShortTitle
        | CtSourceType.StandardNumber
        | CtSourceType.StateProvince
        | CtSourceType.Station
        | CtSourceType.Tag
        | CtSourceType.Theater
        | CtSourceType.ThesisType
        | CtSourceType.Title
        | CtSourceType.Type
        | CtSourceType.Url
        | CtSourceType.Version
        | CtSourceType.Volume
        | CtSourceType.Year
        | CtSourceType.YearAccessed
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AbbreviatedCaseNumber",
                    "type": ForwardRef("CtSourceType.AbbreviatedCaseNumber"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "AlbumTitle",
                    "type": ForwardRef("CtSourceType.AlbumTitle"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Author",
                    "type": CtAuthorType,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "BookTitle",
                    "type": ForwardRef("CtSourceType.BookTitle"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Broadcaster",
                    "type": ForwardRef("CtSourceType.Broadcaster"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "BroadcastTitle",
                    "type": ForwardRef("CtSourceType.BroadcastTitle"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "CaseNumber",
                    "type": ForwardRef("CtSourceType.CaseNumber"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "ChapterNumber",
                    "type": ForwardRef("CtSourceType.ChapterNumber"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "City",
                    "type": ForwardRef("CtSourceType.City"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Comments",
                    "type": ForwardRef("CtSourceType.Comments"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "ConferenceName",
                    "type": ForwardRef("CtSourceType.ConferenceName"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "CountryRegion",
                    "type": ForwardRef("CtSourceType.CountryRegion"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Court",
                    "type": ForwardRef("CtSourceType.Court"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Day",
                    "type": ForwardRef("CtSourceType.Day"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "DayAccessed",
                    "type": ForwardRef("CtSourceType.DayAccessed"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Department",
                    "type": ForwardRef("CtSourceType.Department"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Distributor",
                    "type": ForwardRef("CtSourceType.Distributor"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Edition",
                    "type": ForwardRef("CtSourceType.Edition"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Guid",
                    "type": ForwardRef("CtSourceType.Guid"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Institution",
                    "type": ForwardRef("CtSourceType.Institution"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "InternetSiteTitle",
                    "type": ForwardRef("CtSourceType.InternetSiteTitle"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Issue",
                    "type": ForwardRef("CtSourceType.Issue"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "JournalName",
                    "type": ForwardRef("CtSourceType.JournalName"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "LCID",
                    "type": ForwardRef("CtSourceType.Lcid"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Medium",
                    "type": ForwardRef("CtSourceType.Medium"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Month",
                    "type": ForwardRef("CtSourceType.Month"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "MonthAccessed",
                    "type": ForwardRef("CtSourceType.MonthAccessed"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "NumberVolumes",
                    "type": ForwardRef("CtSourceType.NumberVolumes"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Pages",
                    "type": ForwardRef("CtSourceType.Pages"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "PatentNumber",
                    "type": ForwardRef("CtSourceType.PatentNumber"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "PeriodicalTitle",
                    "type": ForwardRef("CtSourceType.PeriodicalTitle"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "ProductionCompany",
                    "type": ForwardRef("CtSourceType.ProductionCompany"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "PublicationTitle",
                    "type": ForwardRef("CtSourceType.PublicationTitle"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Publisher",
                    "type": ForwardRef("CtSourceType.Publisher"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "RecordingNumber",
                    "type": ForwardRef("CtSourceType.RecordingNumber"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "RefOrder",
                    "type": ForwardRef("CtSourceType.RefOrder"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Reporter",
                    "type": ForwardRef("CtSourceType.Reporter"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "SourceType",
                    "type": StSourceType1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "ShortTitle",
                    "type": ForwardRef("CtSourceType.ShortTitle"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "StandardNumber",
                    "type": ForwardRef("CtSourceType.StandardNumber"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "StateProvince",
                    "type": ForwardRef("CtSourceType.StateProvince"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Station",
                    "type": ForwardRef("CtSourceType.Station"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Tag",
                    "type": ForwardRef("CtSourceType.Tag"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Theater",
                    "type": ForwardRef("CtSourceType.Theater"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "ThesisType",
                    "type": ForwardRef("CtSourceType.ThesisType"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Title",
                    "type": ForwardRef("CtSourceType.Title"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Type",
                    "type": ForwardRef("CtSourceType.Type"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "URL",
                    "type": ForwardRef("CtSourceType.Url"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Version",
                    "type": ForwardRef("CtSourceType.Version"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Volume",
                    "type": ForwardRef("CtSourceType.Volume"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Year",
                    "type": ForwardRef("CtSourceType.Year"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "YearAccessed",
                    "type": ForwardRef("CtSourceType.YearAccessed"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class AbbreviatedCaseNumber:
        value: str = field()

    @dataclass(kw_only=True)
    class AlbumTitle:
        value: str = field()

    @dataclass(kw_only=True)
    class BookTitle:
        value: str = field()

    @dataclass(kw_only=True)
    class Broadcaster:
        value: str = field()

    @dataclass(kw_only=True)
    class BroadcastTitle:
        value: str = field()

    @dataclass(kw_only=True)
    class CaseNumber:
        value: str = field()

    @dataclass(kw_only=True)
    class ChapterNumber:
        value: str = field()

    @dataclass(kw_only=True)
    class City:
        value: str = field()

    @dataclass(kw_only=True)
    class Comments:
        value: str = field()

    @dataclass(kw_only=True)
    class ConferenceName:
        value: str = field()

    @dataclass(kw_only=True)
    class CountryRegion:
        value: str = field()

    @dataclass(kw_only=True)
    class Court:
        value: str = field()

    @dataclass(kw_only=True)
    class Day:
        value: str = field()

    @dataclass(kw_only=True)
    class DayAccessed:
        value: str = field()

    @dataclass(kw_only=True)
    class Department:
        value: str = field()

    @dataclass(kw_only=True)
    class Distributor:
        value: str = field()

    @dataclass(kw_only=True)
    class Edition:
        value: str = field()

    @dataclass(kw_only=True)
    class Guid:
        value: str = field()

    @dataclass(kw_only=True)
    class Institution:
        value: str = field()

    @dataclass(kw_only=True)
    class InternetSiteTitle:
        value: str = field()

    @dataclass(kw_only=True)
    class Issue:
        value: str = field()

    @dataclass(kw_only=True)
    class JournalName:
        value: str = field()

    @dataclass(kw_only=True)
    class Lcid:
        value: str = field()

    @dataclass(kw_only=True)
    class Medium:
        value: str = field()

    @dataclass(kw_only=True)
    class Month:
        value: str = field()

    @dataclass(kw_only=True)
    class MonthAccessed:
        value: str = field()

    @dataclass(kw_only=True)
    class NumberVolumes:
        value: str = field()

    @dataclass(kw_only=True)
    class Pages:
        value: str = field()

    @dataclass(kw_only=True)
    class PatentNumber:
        value: str = field()

    @dataclass(kw_only=True)
    class PeriodicalTitle:
        value: str = field()

    @dataclass(kw_only=True)
    class ProductionCompany:
        value: str = field()

    @dataclass(kw_only=True)
    class PublicationTitle:
        value: str = field()

    @dataclass(kw_only=True)
    class Publisher:
        value: str = field()

    @dataclass(kw_only=True)
    class RecordingNumber:
        value: str = field()

    @dataclass(kw_only=True)
    class RefOrder:
        value: str = field()

    @dataclass(kw_only=True)
    class Reporter:
        value: str = field()

    @dataclass(kw_only=True)
    class ShortTitle:
        value: str = field()

    @dataclass(kw_only=True)
    class StandardNumber:
        value: str = field()

    @dataclass(kw_only=True)
    class StateProvince:
        value: str = field()

    @dataclass(kw_only=True)
    class Station:
        value: str = field()

    @dataclass(kw_only=True)
    class Tag:
        value: str = field()

    @dataclass(kw_only=True)
    class Theater:
        value: str = field()

    @dataclass(kw_only=True)
    class ThesisType:
        value: str = field()

    @dataclass(kw_only=True)
    class Title:
        value: str = field()

    @dataclass(kw_only=True)
    class Type:
        value: str = field()

    @dataclass(kw_only=True)
    class Url:
        value: str = field()

    @dataclass(kw_only=True)
    class Version:
        value: str = field()

    @dataclass(kw_only=True)
    class Volume:
        value: str = field()

    @dataclass(kw_only=True)
    class Year:
        value: str = field()

    @dataclass(kw_only=True)
    class YearAccessed:
        value: str = field()
