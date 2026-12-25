# Versions

The collection, every dataset and every schema have a version of their own, written as `major.minor.patch`.

| | Major | Minor | Patch |
| --- | --- | --- | --- |
| Collection | A dataset is removed, a schema breaks, or a licence changes | A dataset is added, or records change | Text, metadata or a small correction |
| Dataset | The meaning of the data changes | Records are added or calculated anew | Values are corrected |
| Schema | A column is removed, renamed or changes its type | A column is added | A description changes |

A published version is never changed. A mistake is corrected in a new version, and the old one stays available. The version of
the website of Open Voynich has nothing to do with the version of the data.

Addresses with a version such as `v1.0.0` always give the same file. Use them in papers and programs. Addresses with the name of a
branch give the newest file. What changed is in [CHANGELOG.md](../CHANGELOG.md).
