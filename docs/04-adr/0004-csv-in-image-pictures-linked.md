---
status: accepted
date: 2026-11-21
decision-makers: project maintainers
---

# CSV files in the image, pictures linked from GitHub

## Context and Problem Statement

The four CSV files total about 4 MB. The pictures total about 2.1 GB of WebP files, held in the BD_Products_CSV repository. The stack must work offline once the image is pulled, as the README says, and most users need only the search results and the picture links. Should the pictures be copied into the image, and where should the CSV data come from?

## Considered Options

* CSV files built into the indexer image, pictures linked from GitHub (chosen)
* Copy the pictures into the image
* Host the pictures in object storage
* Mount the CSV files at run time

## Decision Outcome

Chosen option: "CSV files built into the indexer image, pictures linked from GitHub", because the CSV files are small and the pictures are large. The indexer image contains the four CSV files, which the Dockerfile downloads at build time. Pictures are not copied. Each product stores a picture URL that points to the BD_Products_CSV repository on GitHub.

### Consequences

* Good, because the image is small: about the size of the CSV files plus Python.
* Good, because the data version can be pinned at build time with the `DATA_REF` build argument.
* Bad, because the pictures need the internet and GitHub to be reachable.

### Confirmation

`indexer/Dockerfile` has one `ADD` line per store CSV file and no picture files. `indexer/indexer.py` builds each `image_url` from `IMAGE_BASE_URL`. Picture links that break when the data repository moves are recorded as [risk R-04](../02-arc42/11-risks-and-technical-debt.md). The default `DATA_REF` is `main`, so the data is only pinned when the build sets it ([risk R-01](../02-arc42/11-risks-and-technical-debt.md)).

### Pros and Cons of the Options

#### Copy the pictures into the image

* Good, because pictures work fully offline.
* Bad, because about 2.1 GB is added to the image, which makes pulls and builds slower. The README says the pictures are not in the image.

#### Host the pictures in object storage

* Good, because pictures do not depend on GitHub.
* Bad, because it needs an account and costs money, and it adds a service to run (inferred).

#### Mount the CSV files at run time

* Good, because it uses a local copy of the data.
* Bad, because the picture links still use the GitHub URL unless `IMAGE_BASE_URL` is also set. It is supported as an option, but it is not the default, because the default must work with no extra steps.

## More Information

Backfilled on 2026-12-05 from the code and converted to MADR on 2026-12-06. Evidence: `indexer/Dockerfile`, `indexer/indexer.py`, `README.md`, `docker-compose.yml`. The date is the first commit that added the Dockerfile, 2026-11-21. The original reasoning was not recorded; points marked (inferred) are reconstructed.
