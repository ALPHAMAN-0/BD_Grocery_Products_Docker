# ADR-0004: CSV files in the image, pictures linked from GitHub

**Date**: unknown
**Status**: accepted
**Deciders**: repository maintainers
**Backfilled**: yes, reconstructed from the code on 2026-12-05. The original decision date is unknown.

## Context
The four CSV files total about 4 MB. The pictures total about 2.1 GB of WebP files, in the BD_Products_CSV repository. The stack must work offline once the image is pulled, as the README says. Most users need only the search results and the picture links.

## Decision
The indexer image contains the four CSV files, which the Dockerfile downloads at build time. Pictures are not copied. Each product stores a picture URL that points to the BD_Products_CSV repository on GitHub.

## Alternatives Considered
### Alternative 1: Copy pictures into the image
- **Pros**: Fully offline pictures.
- **Cons**: About 2.1 GB added to the image. Slower pulls and builds.
- **Why not**: The README says the pictures are not in the image.

### Alternative 2: Host pictures in object storage
- **Pros**: Independent of GitHub.
- **Cons**: Needs an account and cost. Adds a service to run.
- **Why not**: (inferred) The stack is meant to run on one machine with no hosted services.

### Alternative 3: Mount the CSV files at run time
- **Pros**: Uses a local copy of the data.
- **Cons**: Needs a local clone of the data. The picture links still use the GitHub URL, unless `IMAGE_BASE_URL` is also set.
- **Why not**: Supported as an option, but not the default. The default must work with no extra steps.

## Consequences
### Positive
- The image is small, about the size of the CSV files plus Python.
- The data version can be pinned at build time with `DATA_REF`.

### Negative
- Pictures need the internet and GitHub to be reachable.

### Risks
- Picture links break if the data repository moves or the branch changes (see [risk R-04](../architecture/11-risks-and-technical-debt.md)).
