# AGENTS.md — flext-tap-oracle-wms

Law: `~/.agents/rules/law.md`. Workspace contract: the branch-matched
[FLEXT root](https://github.com/flext-sh/flext/blob/0.12.0-dev/AGENTS.md)
(`../AGENTS.md` inside the workspace). This file holds only this package's facts.

**Package:** `flext_tap_oracle_wms` · deps: `flext-cli`, `flext-core`, `flext-meltano`,
`flext-oracle-wms`

## Overview

Singer **tap** (extractor) for Oracle WMS. Thin driver over `flext-meltano` (ADR-006),
delegating WMS access to `flext-oracle-wms`.

## Structure

```text
src/flext_tap_oracle_wms/
├── api.py            # FlextTapOracleWmsService(FlextMeltanoTapServiceBase)
├── tap.py            # FlextTapOracleWms(m.Meltano.SingerTapBase), backed by FlextOracleWmsUtilities
├── streams.py        # FlextTapOracleWmsStreams.WmsStream
├── __main__.py
├── constants.py typings.py protocols.py models.py utilities.py   # AUTO-GENERATED facets
```

## Code Map

| Symbol                               | Kind  | Location     | Role                         |
| ------------------------------------ | ----- | ------------ | ---------------------------- |
| `FlextTapOracleWmsService`           | class | `api.py`     | `FlextMeltanoTapServiceBase` |
| `FlextTapOracleWms`                  | class | `tap.py`     | `m.Meltano.SingerTapBase`    |
| `FlextTapOracleWmsStreams.WmsStream` | class | `streams.py` | stream impl                  |

## Conventions (specific to this package)

- Config is exposed through the Singer `self.config` contract; WMS settings remain
  namespaced.
- Config/settings canonical pattern: ADR-005 (SSOT) and ADR-024 (DI config contract).
- Codemod governance (ast-grep + make mod): ADR-014.

## Commands

Run from the workspace root (selector-free; the root dispatcher routes to every
member — `PROJECT=` is not a root Make variable):

```bash
make check
make tests
```
