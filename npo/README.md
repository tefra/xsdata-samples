# [NPO API](https://github.com/npo-poms)

## Download

```console
$ xsdata download https://rs.poms.omroep.nl/v1/schema/urn:vpro:api:2013 --output npo/schemas
```

The main schema is saved as `urn:vpro:api:2013`, rename it to `api_2013.xsd`.

## Notes

This suite works a lot with **xs:anyType** derived elements and the binding tests check
the lookup capabilities of the xml parser.

## Invoke Commands

```console
$ inv npo.build
$ inv npo.test
$ inv npo.mypy
```
