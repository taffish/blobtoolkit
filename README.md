# taf-blobtoolkit

TAFFISH wrapper for [BlobToolKit](https://blobtoolkit.genomehubs.org/),
the BlobTools2 platform for genome assembly quality control, cobiont and
contaminant inspection, BlobDir datasets, filtering, and interactive assembly
visualization.

Package identity:

- name: `blobtoolkit`
- command: `taf-blobtoolkit`
- version: `4.5.5-r1`
- kind: `tool`
- image: `ghcr.io/taffish/blobtoolkit:4.5.5-r1`
- upstream source: `genomehubs/blobtoolkit`
- upstream tag: `4.5.5`
- upstream CLI runtime string: `blobtoolkit v4.5.4`
- primary upstream command: `blobtools`
- native platform: `linux/amd64`

## What This App Packages

This app packages the upstream BlobToolKit Python CLI from tag `4.5.5`. It uses
Bioconda `blobtoolkit=4.5.3` as a pinned dependency base, then installs the
checksummed `4.5.5` source over that environment. The primary upstream command
is `blobtools`; invoke its subcommands as `taf-blobtoolkit blobtools ...`.

It also installs:

- `btk`, the upstream aggregate CLI.
- `blobtoolkit-host==4.5.1` from the same upstream source tag, because
  `blobtools host` and local `blobtools view` load that optional package.
- the upstream `blobtoolkit-api-linux` and `blobtoolkit-viewer-linux` binaries
  from the GitHub `4.5.0` release assets.
- Firefox, geckodriver, Selenium, PyVirtualDisplay, and Xvfb for local viewer
  and plot commands.

The version split is upstream-derived and intentional. The Git tag is `4.5.5`,
but its root `setup.py`, `blobtools --version`, and `btk --version` still report
`4.5.4`; the tag itself only changes upstream wheel validation after the
`4.5.4` code bump. Bioconda currently stops at `4.5.3`, so it is not used as
the final code source. GitHub Releases and standalone API/viewer binaries still
stop at `4.5.0`, so those checksummed assets remain in use.

## Scope

This app supports:

- `blobtools create`, `add`, `filter`, `remove`, `replace`, and `validate`
  for BlobDir creation and command-line dataset manipulation.
- BUSCO and Compleasm full-table parsing through `blobtools add --busco`.
- `blobtools view` and `blobtools host` for local viewer/plot workflows, with
  the upstream host deprecation note preserved.
- `btk --version` and `btk blobtools ...` command-mode access.
- ordinary command mode for helper commands in the same container.

This app does not bundle:

- BUSCO lineages.
- NCBI taxonomy dumps, `nt`, UniProt, or DIAMOND/BLAST databases.
- input assemblies, read datasets, or public hosted BlobToolKit datasets.
- the full production [sanger-tol/blobtoolkit](https://pipelines.tol.sanger.ac.uk/blobtoolkit)
  Nextflow pipeline.
- a persistent public web service.

The full production analysis pipeline remains an upstream workflow with large
external resources. This TAFFISH app is the local BlobTools2 CLI/runtime layer.

## Installation

Install from the public TAFFISH Hub index:

```sh
taf update
taf install blobtoolkit
```

Install the exact release:

```sh
taf install blobtoolkit 4.5.5-r1
```

For local testing before publication:

```sh
taf install --from .
```

## Basic Usage

Show TAFFISH app help and version:

```sh
taf-blobtoolkit --help
taf-blobtoolkit --version
taf-blobtoolkit --compile
```

Show upstream help and version:

```sh
taf-blobtoolkit blobtools --help
taf-blobtoolkit blobtools --version
taf-blobtoolkit btk --version
taf-blobtoolkit btk blobtools --help
```

Use the explicit upstream command form for BlobToolKit subcommands. This avoids
TAFFISH command-mode ambiguity with subcommand names such as `create` and
`filter`:

```sh
taf-blobtoolkit blobtools create --fasta assembly.fa AssemblyBlobDir
taf-blobtoolkit blobtools validate AssemblyBlobDir
taf-blobtoolkit blobtools filter --param length--Min=1000000 --table table.tsv AssemblyBlobDir
```

## BlobDir Inputs And Outputs

BlobToolKit uses a file-based dataset directory called a BlobDir. A BlobDir
contains `meta.json` plus one JSON file per field, such as identifiers, length,
GC, taxonomy, coverage, or BUSCO data.

Create an initial BlobDir from an assembly FASTA:

```sh
taf-blobtoolkit blobtools create --fasta assembly.fa AssemblyBlobDir
```

Add common analysis outputs:

```sh
taf-blobtoolkit blobtools add --busco full_table.tsv AssemblyBlobDir
taf-blobtoolkit blobtools add --cov reads.bam AssemblyBlobDir
taf-blobtoolkit blobtools add --hits blast.tsv --taxdump taxdump/ AssemblyBlobDir
```

Filter and export a table:

```sh
taf-blobtoolkit blobtools filter \
  --param length--Min=1000000 \
  --table table.tsv \
  AssemblyBlobDir
```

Create a filtered BlobDir:

```sh
taf-blobtoolkit blobtools filter \
  --param length--Min=1000000 \
  --output AssemblyBlobDir.long \
  AssemblyBlobDir
```

Validate a BlobDir:

```sh
taf-blobtoolkit blobtools validate AssemblyBlobDir
taf-blobtoolkit blobtools validate --basic AssemblyBlobDir
```

## Viewer And Ports

`blobtools view` can start a local viewer/API pair or generate plots. Upstream
currently describes `blobtoolkit-host` as deprecated because packaging the API
and Viewer inside a Python package caused package-size and hosting issues. This
TAFFISH image includes the `4.5.0` API/viewer release binaries so the command
surface is available, but the long-term upstream recommendation is to use the
standalone viewer/API installation or the production pipeline where needed.

For local viewer work, map the viewer/API port range from the host. Bind to
`127.0.0.1` unless you have external access control:

```sh
TAFFISH_CONTAINER_BACKEND=docker \
TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8000-8099:8000-8099" \
taf-blobtoolkit blobtools view --local AssemblyBlobDir
```

Podman uses the same pattern:

```sh
TAFFISH_CONTAINER_BACKEND=podman \
TAFFISH_PODMAN_RUN_ARGS="-p 127.0.0.1:8000-8099:8000-8099" \
taf-blobtoolkit blobtools view --local AssemblyBlobDir
```

On a remote server, keep the service bound to localhost and tunnel the selected
ports. If BlobToolKit chooses ports `8000` and `8001`, for example:

```sh
ssh -L 8000:127.0.0.1:8000 -L 8001:127.0.0.1:8001 user@server
```

The exact URL is printed by upstream `blobtools view` after startup. If a port
is occupied, pass a different range to BlobToolKit:

```sh
taf-blobtoolkit blobtools view --ports 8100-8199 --local AssemblyBlobDir
```

## Command Mode

TAFFISH tool apps support automatic command mode. A first non-option argument
can run an executable inside the same container:

```sh
taf-blobtoolkit btk --version
taf-blobtoolkit blobtools validate --basic AssemblyBlobDir
taf-blobtoolkit python -c 'import blobtools; print(blobtools.__version__)'
taf-blobtoolkit firefox --version
```

Use command mode for upstream `--help` and `--version` flags because those names
are also TAFFISH wrapper options:

```sh
taf-blobtoolkit blobtools --help
taf-blobtoolkit blobtools --version
```

## Resources And Databases

BlobToolKit can consume many external analysis products. This image does not
download or embed the large reference resources needed for full production
analysis. Prepare or mount these resources yourself and pass their paths to the
upstream commands:

- `--taxdump taxdump/` for NCBI taxonomy when adding taxonomic hits.
- BUSCO `full_table.tsv` files from an external BUSCO run.
- BLAST/DIAMOND tabular outputs and their associated database provenance.
- BAM/SAM/CRAM read alignments for coverage fields.
- input assemblies and read data.

Runtime network access is not required for the smoke-tested BlobDir operations.
Commands that explicitly fetch remote hosted datasets, use public viewer hosts,
or download databases require network access by normal upstream design.

## Platform

The app is native `linux/amd64` only. The Python package itself is `noarch`, but
the bundled upstream API/viewer release binaries are linux x86-64. The
TAFFISH wrapper embeds Docker/Podman `--platform linux/amd64`, so Apple Silicon
and other arm64 hosts can run it through amd64 container emulation when the
local backend supports that. This is not native arm64 support.

Apptainer behavior depends on whether the host system can run amd64 images and
how the site configures networking for viewer commands.

## Boundaries

This app is a tool wrapper, not a TAFFISH flow. It does not choose assembly QC
thresholds, contamination filters, taxonomy interpretation, database versions,
or publication criteria for the user.

It also does not replace the upstream production Nextflow pipeline. The upstream
README recommends the latest BlobToolKit pipeline for complete analysis sets and
viewer-ready datasets:

```text
https://pipelines.tol.sanger.ac.uk/blobtoolkit
```

Use this app when you need a stable TAFFISH runtime for the BlobTools2 CLI and
local BlobDir operations inside a command-level reproducible environment.

## Testing

The smoke test covers:

- package metadata and version consistency.
- `blobtools` and `btk` help/version output.
- subcommand help for `create`, `filter`, `validate`, `view`, and `host`.
- Python importability of BlobToolKit, Selenium, PyVirtualDisplay, YAML/uJSON,
  and `blobtoolkit-host`.
- existence of `blobtoolkit-api`, `blobtoolkit-viewer`, Firefox, geckodriver,
  and Xvfb.
- a self-contained offline functional path that creates a tiny FASTA-derived
  BlobDir, validates it, filters it, checks the exported table, and imports a
  small Compleasm BUSCO-compatible result.

The smoke test does not start a long-lived browser session, download databases,
or validate scientific interpretation on production assemblies.

## License And Citation

TAFFISH app packaging: Apache-2.0.

Upstream BlobToolKit: MIT.

Upstream citation guidance:

- Challis R, Richards E, Rajan J, Cochrane G, Blaxter M. BlobToolKit:
  Interactive quality assessment of genome assemblies. G3. 2020.
  DOI: `10.1534/g3.119.400908`
- Challis R, Blaxter M. Snail plots are badges of genome assembly quality.
  bioRxiv. 2025. DOI: `10.1101/2025.11.20.689594`

## Upstream

- Homepage: <https://blobtoolkit.genomehubs.org/>
- Source: <https://github.com/genomehubs/blobtoolkit>
- Tag used here: <https://github.com/genomehubs/blobtoolkit/tree/4.5.5>
- Tutorials: <https://blobtoolkit.genomehubs.org/blobtools2/blobtools2-tutorials/>
- Production pipeline: <https://pipelines.tol.sanger.ac.uk/blobtoolkit>
- Bioconda package: <https://anaconda.org/bioconda/blobtoolkit>
- GitHub `4.5.0` binary assets: <https://github.com/genomehubs/blobtoolkit/releases/tag/4.5.0>
