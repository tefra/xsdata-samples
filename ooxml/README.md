# [Office Open XML](https://ecma-international.org/publications-and-standards/standards/ecma-376/) - Word, Excel and PowerPoint files

The transitional schemas of ECMA-376, 5th edition, the ones Microsoft Office writes by
default.

## CodeGen

This suite is testing large schemas that depend on each other in circles.

- Auto generated models with clusters style, the other styles stop with a circular
  dependency error
- Compound fields, the order of the elements is lost without them
- The parts are read directly from the documents, a `.docx` file is a zip with XML files
- The parts that don't validate against the schemas are skipped, almost all of them use
  Microsoft extensions, through `mc:Ignorable`
- The output is validated against the schemas and has the same elements as the part, in
  the same order. The document properties can be in any order

## Limitations

- The parts of strict documents and the parts common to all packages, like
  `[Content_Types].xml`, have other namespaces and aren't tested
- `ST_PitchFamily` is a number with values like `02`, the generator warns and uses
  strings

## Sources

- `schemas`: `OfficeOpenXML-XMLSchema-Transitional.zip` in
  [Part 4 of ECMA-376, 5th edition](https://ecma-international.org/wp-content/uploads/ECMA-376-4_5th_edition_december_2016.zip),
  unmodified. Copyright Ecma International,
  [Ecma text copyright policy](https://www.ecma-international.org/policies/by-ipr/ecma-text-copyright-policy)
- [dotnet/Open-XML-SDK](https://github.com/dotnet/Open-XML-SDK), the documents in
  `TestFiles`, included as a git submodule at the `v3.5.1` tag. MIT

## Invoke Commands

```console
$ inv ooxml.build
$ inv ooxml.test
$ inv ooxml.mypy
```
