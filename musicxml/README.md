# [MusicXML](https://www.w3.org/2021/06/musicxml40/) - Music notation

The W3C Music Notation Community Group format for sheet music, version 4.0.

## CodeGen

This suite is testing the dtd code generator with repeating and optional groups, like
`(beats, beat-type)+`.

- Auto generated models with clusters style from `partwise.dtd`
- Compound fields, the order of the elements is lost without them
- The samples that don't validate against the DTD are skipped
- The output is validated against the DTD and has the same elements, text and attributes
  as the sample, in the same order. Attributes with the default value of the DTD aren't
  written

## Sources

Included as git submodules:

- [w3c-cg/musicxml](https://github.com/w3c-cg/musicxml), the DTDs, at the `v4.0` tag.
  [W3C Community Final Specification Agreement](https://www.w3.org/community/about/agreements/final/)
- [w3c-cg/musicxmlTestSuite](https://github.com/w3c-cg/musicxmlTestSuite), the samples,
  unmodified. MIT

## Invoke Commands

```console
$ inv musicxml.build
$ inv musicxml.test
$ inv musicxml.mypy
```
