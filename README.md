# BlobToolKit

BlobToolKit helps assess genome assembly quality by displaying and filtering records in local BlobDir datasets.

BlobToolKit is developed by the [BlobToolKit project](https://blobtoolkit.genomehubs.org/). [TAFFISH](https://taffish.com) maintains this package and its container images.

> If you find TAFFISH useful in your research, please [cite our paper](https://doi.org/10.1093/bioinformatics/btag825).

**TAFFISH Tool** · `blobtoolkit` · `4.6.0-r1`

📖 **Usage guide** — See how to install and use this version on [TAFFISH Hub](https://taffish.github.io/en/apps/blobtoolkit/4.6.0-r1/).\
📦 **Container images** — Available on [Docker Hub](https://hub.docker.com/r/taffish/blobtoolkit) and [GHCR](https://github.com/taffish/blobtoolkit/pkgs/container/blobtoolkit).

**[Installation](#installation) · [Quick Start](#quick-start) · [Usage](#usage) · [Web Interface](#web-interface) · [Inputs and Outputs](#inputs-and-outputs) · [Technical Details](#technical-details) · [Citation](#license-and-citation)**

## What's Included

BlobToolKit 4.6.0 includes command-line tools and local browser services for Linux amd64. Name a program after the launcher.

- **Assembly reports** — `blobtools` is the default for creating, validating and plotting BlobDirs. `btk` also dispatches BlobTools commands. The pipeline and production taxonomy files are separate.
- **Local browsing** — `blobtoolkit-serve` starts `blobtoolkit-viewer` and `blobtoolkit-api` from the 4.5.4 release. Keep both ports private. There is no login or TLS.
- **Rendering and older services** — `blobtk` provides local rendering. `btk blobtools` dispatches BlobTools commands. The original `blobtoolkit-host` and `blobtools host` interfaces are deprecated.

Use fresh working copies. Replacement and removal can delete existing files even on failure. Link checks can send identifiers over the network.

## Installation

New to TAFFISH? [Install TAFFISH](https://github.com/taffish/taffish-docs/blob/main/en/quick-start.en.md#install-taffish) and prepare a supported container backend first.

Container platforms: `linux/amd64`.

```sh
taf update
taf install blobtoolkit 4.6.0-r1
```

## Quick Start

Start in a private, writable directory containing `assembly.fa` and choose an unused `Mini` directory name.

```sh
taf-blobtoolkit-v4.6.0-r1 blobtools create --fasta assembly.fa Mini
```

Read `Mini/meta.json` for the dataset description and `Mini/length.json` for lengths in FASTA record order.

## Usage

### Installation and command dispatch

Install the exact release from TAFFISH Hub with

```sh
taf update
taf install blobtoolkit 4.6.0-r1
taf-blobtoolkit --version
taf-blobtoolkit --help
taf-blobtoolkit --compile
```

`taf install blobtoolkit` selects the current indexed release.
`taf install --from .` installs the local project when its image is available.
To test a local source checkout with its matching image, see
[Running from source](#running-from-source).

`blobtools` is the default program. Supply its name explicitly before a
subcommand. The first non-option word selects an executable. For instance,
`taf-blobtoolkit create` would look for an executable named `create`.
`--` ends TAFFISH option parsing and keeps command dispatch in effect.
Use command mode for upstream help, version, and tools in the same environment.

```sh
taf-blobtoolkit blobtools --help
taf-blobtoolkit blobtools --version
taf-blobtoolkit btk --version
taf-blobtoolkit btk blobtools --help
taf-blobtoolkit firefox --version
taf-blobtoolkit python -c "'import blobtools; print(blobtools.__version__)'"
```

In 4.6.0, `btk -h` and `btk --help` print only a usage line to stderr
and exit 1 with empty stdout. Run `taf-blobtoolkit btk` without arguments
to read the full `btk` help on stdout. It still exits 1. For BlobTools
help, use `taf-blobtoolkit btk blobtools --help` (exit 0).

Bare `taf-blobtoolkit btk blobtools` prints the BlobTools command list
on stdout and exits 1. The `btk blobtools` form starts a child process
for `create`, `add`, `replace`, `remove`, `filter`, `validate`, `view` and
`host`. Keep the same file and network precautions for both entry points.
Use the direct `blobtools` form for scripts that depend on its exit status.
Check diagnostics and outputs as well as the status.

* With no y axis, `blobtools view --plot --view blob --format svg Mini`
  aborted (134). The same arguments after `btk blobtools` produced the
  same diagnostic (`Plot axis not defined: y`) and exit 250. Neither wrote
  an image. Check the fields or use `--view snail` for basic data.
* Ctrl-C during `blobtools host` and `btk blobtools host` gave 130.
  The latter also printed `KeyboardInterrupt`. Verify that both services
  stopped. Use `blobtoolkit-serve` for a private browser session.
* For short version queries, `-v` worked after `btk`, `blobtools`,
  `btk blobtools`, each direct BlobTools subcommand and
  `btk blobtools validate`. Standalone `blobtoolkit-host -v` reports
  `blobtoolkit-host v4.6.0`. The helper has no version switch.
  Use `taf-blobtoolkit blobtoolkit-serve --help` for its options.

TAFFISH 0.13 builds a shell command. Use trusted arguments, simple names
and no shell metacharacters. Ordinary quotes can be consumed before the
container command runs. Preserve literal inner quotes for spaces and examine
`--compile` before running unfamiliar commands.

```sh
taf-blobtoolkit blobtools validate --basic "'Case With Spaces/Demo'"
taf-blobtoolkit blobtools filter --param length--Min=20 \
  --table "'Case With Spaces/out table.tsv'" "'Case With Spaces/Demo'"
```

<details>
<summary>Local files and plots</summary>

Run in a writable, private working directory. This example writes two
artificial records. Choose a new folder to avoid overwriting existing files.

```sh
printf '>contig_alpha\nACGTACGTACGTACGTACGTACGT\n>contig_beta\nACGTNNNNACGT\n' > assembly.fa
taf-blobtoolkit blobtools create --fasta assembly.fa Mini
taf-blobtoolkit blobtools validate --basic Mini
taf-blobtoolkit blobtools filter --param length--Min=20 \
  --table table.tsv --summary summary.json Mini
taf-blobtoolkit blobtools filter --param length--Min=20 --output Long Mini
taf-blobtoolkit blobtools view --plot --view snail --format svg Mini
```

`Mini/meta.json` describes the dataset. `identifiers.json`, `length.json`,
`gc.json` and `ncount.json` store arrays in record order. The example lengths
are 24 and 12. Expect only `contig_alpha` in `table.tsv` and the new BlobDir
`Long`. Read back its identifiers, the base composition in `summary.json` and the image
`Mini.snail.svg`. The threshold only illustrates the command syntax.

| Task | Command after `taf-blobtoolkit blobtools` | Inputs and effects |
| --- | --- | --- |
| Validate | `validate --basic Mini` or `validate Mini` | Basic checks accept the example. Full validation requires assembly accession, prefix and taxon name. Supply matching metadata when creating a new dataset. |
| Add fields | `add --busco full_table.tsv Mini` | BUSCO or Compleasm full table. Creates lineage-specific fields and updates metadata in place. |
| Add coverage | `add --cov reads.bam Mini` | Use a sorted BAM copy with its matching .bam.csi. Check [Alignment files](#alignment-files) for SAM, CRAM and side effects. |
| Import hits | `add --hits hits.tsv --taxdump taxdump/ Mini` | Matching columns and taxonomy, new local fields and possibly a parsed cache. |
| Annotate | `add --key "assembly.name='Two Words'" Mini` | Writes nested metadata. Use `replace --key assembly.name=Second Mini` on a copy to overwrite a value. |
| Drop fields | `remove --field tag Mini` or `remove --busco Mini` | In-place deletion. Check metadata and the safety notes below first. |
| Select | `filter --json ids.json --table picked.tsv Mini` | A Viewer-style file such as `{"identifiers":["contig_alpha"]}`. Verify the actual output IDs. |
| Export | `filter --param length--Min=20 --fasta assembly.fa Mini` | Writes `assembly.filtered.fa`. `--text` and `--fastq` export corresponding inputs. FASTQ needs `--cov` with BAM or CRAM and may write an index next to the input. |
| Render | `view --plot --view snail --format png Mini` | Local `blobtk` rendering. Blob and cumulative plots depend on the selected data fields. |
| Browse | `blobtoolkit-serve` is a separate executable | Use the next section. Download SVG or PNG from the browser to the client computer. |

`blobtools validate --example` still requires a path. It checks the supplied
file or the directory's `meta.json` first. If that file is missing, it prints
`Validating example file.` and tries `data/example/FXWY01/meta.json`.
The installed main package lacks this example, so the fallback reports
`NOT VALID` and exits 1 even with `--basic`. Omit `--example` and use your
own complete BlobDir or run `validate --basic Mini` on the new dataset above.
The same distinction applies to `btk blobtools validate --example`.
Check that your intended file exists before interpreting the result.

#### File safety

The wrapper preserves the following upstream 4.6.0 behaviors. Work on
disposable copies. Keep original inputs, backups, logs and unrelated files
outside the BlobDir. Validate the result and compare it with the original
before accepting changes.

* `replace`, `add --replace` or `create --replace` together with `--meta` and either `--fasta`
  or `--bed` can unlink every non-hidden file in the target **before** reading
  the replacement data. Even a missing FASTA can leave the directory empty.
  A failed `create` can leave an empty output directory.
  Use `create` in a fresh directory. Reusing a BlobDir with a different
  FASTA mixed old lengths (32, 12) with new metadata (span 8) in a two-record
  example. Even `validate --basic` reported VALID. Discard mixed or partial
  results. Restore from an external copy or recreate from the original inputs.
* `remove` can fail with `AttributeError` when `reads` is absent. With incomplete
  plot axes, it can delete files matching `*.??g`, including PNG, SVG and log
  files, even for a missing field. This affects `--field`, `--busco`,
  `--cov`, `--fasta`, `--hits` and `--all`. Actually dropping fields also
  deleted CHECKSUM and summary.json. Even `--all` retained identifiers
  and metadata including the record count and span. Rebuild from the
  inputs you want to keep. Never use this command to empty a directory.
* A second `add --key` on an existing, nonempty nested value can turn it
  into a list. Use `replace --key` alone on a copy for scalar replacement.
* With a read-only target, `create`, `add --busco`, `add --key`,
  `filter --output` and `filter --table` can all return 0 without writing.
  Test write access first and verify that every requested file is new,
  complete and readable. Compare the field values with the source.
* `filter --list` may silently select all rows. An unknown `--param` field
  can also yield an unfiltered table after a warning. Use `--json` for lists,
  check field names, then verify record IDs and counts even on exit 0.
  No matches can give a header-only table or exit 1 with an incomplete
  output BlobDir. Discard incomplete results. Always choose fresh paths.
  An existing output directory can retain unrelated files on success or
  mix an empty identifiers file with old fields on failure.
  Reusing the input directory for `--output` can replace the source records.
  Pointing `--table` at an input file can truncate it even on failure.
  The table already includes identifiers. Leave it out of `--table-fields`
  to avoid duplicate column names.

#### Import checks

* Avoid headerless `--bed` in 4.6.0. The first row can become a header.
  In a two-row example (ends 32 and 12), `create` kept only the second
  ID. On an existing dataset, `add` gave positions [0, 12] and span 12
  but retained lengths [32, 12]. `replace` changed lengths to [0, 12].
  Basic validation still passed. `--beddir` can select only TSV files
  in a mixed directory or fail when given only BED.
* For full-length records, use a headed `--bedtsv` on a copy or put only
  matching files in a dedicated `--bedtsvdir`. Short intervals can change
  span while the original lengths remain. Check each ID, position, value,
  length and total span against the source. Discard mismatches even on
  VALID. Avoid using short intervals to populate full-length fields.
* `create --blobdb` alone can fail for lack of identifiers and leave
  an empty directory. Supply a matching FASTA at creation or use
  `add --blobdb` with an existing, verified copy. Check the imported fields.
* `add --link` normally tests the URL and can send the **first ID** to
  its destination when expanding `{id}`. Connection errors can leave the
  link absent even on exit 0. Avoid sensitive URLs. Use `--skip-link-test`
  for offline entry and check `links` in meta.json before using any link.
  `create`, `add` and `replace` use the same link handling, including
  through `btk blobtools`. For a normal test, confirm permission to send
  the expanded URL to a reachable service. Check each link separately.
  `--skip-link-test` skips the request for all links in the command.
  A key in the `position` namespace, such as `position.test`, skips the
  request for that link even without the flag. These paths store the URL
  template without verifying it. Check its destination before opening it.

#### Alignment files

Use a separate writable copy of each alignment and its matching indexes.
Keep the originals and backups elsewhere. Check both the result and
neighboring files. These commands have different index behavior.
Confirm the actual file format, index and mount permissions before running.
A filename alone cannot tell you whether the command will work.

| Alignment on the working copy | `add --cov` | `filter --fastq --cov` |
| --- | --- | --- |
| Sorted BAM with matching CSI | Worked with CSI alone or with BAI present | Check the exported reads against the selected IDs |
| BAM with BAI only | Can fail trying to remove a missing .csi (exit 1) | Export worked with BAI |
| Unindexed BAM | Can create then remove a temporary CSI | Can leave a new .bam.csi next to the input |
| CRAM and CRAI | Can rewrite CRAI and then fail removing a missing .csi (exit 1) | Can rewrite CRAI even when export succeeds |
| SAM | Can abort with BamInvalidIndex. Tests returned 134 directly and 250 via `btk blobtools` | Unsupported suffix, exit 1 |

Prefer BAM with its matching CSI. Avoid SAM. On a writable copy,
both commands can create a missing CRAI and `add` can still exit 1.
With the alignment directory mounted read-only and outputs writable,
both commands worked on BAM with CSI. Export also worked with BAI alone
or CRAM with CRAI, while `add` failed on those inputs. A read-only CRAI
can trigger `Error writing BAM index: BamWriteIndex` even with exit 0.
Verify the exported read IDs and the original index. Without an index,
both commands aborted (134) on read-only BAM or CRAM.
Do not rely on a read-only alignment for operations that need an index
created or replaced.

</details>

### TAFFISH help

```sh
taf-blobtoolkit-v4.6.0-r1 --help
```

See [this release on TAFFISH Hub](https://taffish.github.io/en/apps/blobtoolkit/4.6.0-r1/) for the original help and, where available, structured guides, parameters and command previews.

## Web Interface

### Private browser session

First create `Mini` above. The TAFFISH helper `blobtoolkit-serve` runs the
unmodified upstream API and Viewer together. It checks the input, ports,
processes, dataset response and Viewer settings, prints the browser URL and
SSH command before startup, and announces readiness separately. Use a flat,
trusted BlobDir with no links and a simple basename. The helper exposes
one dataset through a temporary catalog. Use a private host. The service has
no login or TLS and can expose names, paths, identifiers and metadata.

Docker

```sh
TAFFISH_CONTAINER_BACKEND=docker \
TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8801:8080 -p 127.0.0.1:8802:8000" \
taf-blobtoolkit blobtoolkit-serve --host-port 8801 --host-api-port 8802 Mini
```

Podman

```sh
TAFFISH_CONTAINER_BACKEND=podman \
TAFFISH_PODMAN_RUN_ARGS="-p 127.0.0.1:8801:8080 -p 127.0.0.1:8802:8000" \
taf-blobtoolkit blobtoolkit-serve --host-port 8801 --host-api-port 8802 Mini
```

Use a private container network. The upstream processes listen on all
interfaces inside it. Publish only the two host loopback ports and avoid host
network mode. Use an engine and host firewall that enforce loopback isolation.
For a remote host, keep the following SSH session open on the client.

```sh
ssh -N -L 127.0.0.1:8801:127.0.0.1:8801 -L 127.0.0.1:8802:127.0.0.1:8802 user@server
```

Apptainer normally shares the host network and has no Docker-style port
publishing here. It requires isolated networking, a short absolute bind
path with no spaces, and SSH support for forwarding to Unix sockets.
Use a trusted site that permits `--net --network none`. The helper refuses
non-loopback interfaces in SIF or socket mode. If isolation or forwarding
is unavailable, use the Docker or Podman instructions on a private host.

```sh
relay=$(mktemp -d "$PWD/relay.XXXXXXXX")
TAFFISH_CONTAINER_BACKEND=apptainer \
TAFFISH_APPTAINER_RUN_ARGS="--net --network none --bind $relay:$relay" \
taf-blobtoolkit blobtoolkit-serve --host-port 8801 --host-api-port 8802 \
  --socket-dir "$relay/session" Mini
```

On your computer run the printed `ssh -N` command with your login and server.
Wait for `BlobToolKit is ready.` and visit
<http://127.0.0.1:8801/view/Mini/dataset/Mini/snail>. Open Settings or use the
SVG and PNG download controls. The readiness check runs in the container.
If the page or data cannot load, verify **both** mappings and the tunnel.
See `taf-blobtoolkit blobtoolkit-serve --help` for the available options.

* `--port` and `--api-port` set the internal Viewer and API ports, 8080
  and 8000 by default. `--host-port` and `--host-api-port` default to the
  corresponding internal ports. Match browser and forwarded ports. Use
  distinct values from 1024 through 65535 for each pair.
* `--view` accepts `snail` (default), `blob` and `cumulative`.
  `--timeout` sets the startup limit in seconds, 30 by default.
* Stop with Ctrl-C in the foreground terminal (exit 130), then close SSH.
  TERM to the attached Docker or Podman client, or the dedicated foreground
  process group for Apptainer, returns 143. Sending TERM to just the launcher
  or Apptainer starter PID is unreliable. Use an interactive session.
* The helper prints its temporary log location under `/tmp/btk-serve-*`.
  It forwards a log tail on startup failure. It cleans up its own processes,
  logs, verified Viewer resources and sockets on shutdown. Wait for ready
  before visiting the page. The helper first fetches one bundled script,
  identifies the new extraction directory and reserves the other 97 asset
  paths exclusively. It holds open files and checks their identity and
  contents at shutdown. Keep the directory private throughout the session.
* The helper creates the initial API logs and audit files exclusively.
  It tracks rotation at midnight or around 20 MiB using Linux inotify,
  the API's open writers under `/proc` and its audit files. It can also
  verify completed gzip archives against the original open log. Use local
  temporary storage with working file notifications. If ownership cannot
  be confirmed, including after a replacement, extra link or an interrupted
  rotation, cleanup reports an error and leaves unknown objects in place.
  Check the terminal for errors even after a signal or launcher exit.
  Inspect retained paths before removing only verified files from this run.
  After a normal Apptainer stop, remove the
  empty outer directory with `rmdir "$relay"`.

The 4.5.4 Viewer can return its HTML page with HTTP 200 for
`/js/cookies-gcc.js`, `/zxtm/piwik2.js` and site icons. Firefox reports
JavaScript syntax errors for the cookie and analytics scripts. Do not rely
on these site features. Check the dataset ID, record count, Settings menu
and downloads. The route, HTTP status and descriptive text can disagree
with the chart. Check the visible axes, title and contents of each downloaded
file. Avoid using a blank page, fallback chart or incomplete file.

| Fields in the tested BlobDir | Viewer request for blob | Viewer request for cumulative | CLI `view --plot` |
| --- | --- | --- | --- |
| Basic fields only | Snail | Snail | Blob aborted, cumulative worked |
| Only hits with taxonomy added | Cumulative | Cumulative | Blob aborted, cumulative worked |
| Only coverage added | Blank page | Snail | Blob and cumulative worked |
| Hits with taxonomy and coverage | Blob | Cumulative | Blob and cumulative worked |

These results apply to the bundled Viewer 4.5.4 and CLI 4.6.0. Browser
downloads can contain the fallback chart. `--view` selects a starting route.
For a basic dataset choose snail. For a browser blob plot supply and verify
both coverage and classification. The local renderer has separate field
requirements. An undefined y axis in a direct blob plot can abort with
exit 134. Check the available fields before exporting, and verify the file
even when the command succeeds.

#### Original viewer commands

The previous `blobtools view --local Mini` and `--ports 8100-8199 --local`
forms remain available. `blobtools host` and `blobtoolkit-host` are deprecated.
On a non-interactive stream `view --local` can buffer its URL until exit.
For isolated Docker or Podman compatibility tests, adding
`-e PYTHONUNBUFFERED=1` to the corresponding run arguments makes the URL
visible during startup. Check the Viewer and API independently.

**Stopping a session.** In foreground Docker tests of `blobtools view`,
Ctrl-C returned 130 from the TAFFISH launcher and 0 from the direct
Docker client. This happened with local startup (`--ports 8100-8199 --local`,
`--remote` or `--interactive`) and with a live `--host` (`--local` or either
default plot wait below). Sending SIGINT only to the container during
either `--local` wait gave 0 from both.

For `btk blobtools view`, both returned 130 on foreground Ctrl-C in the
three startup tests and the `--local` test with a live `--host`. Both also
returned 130 for SIGINT sent only to the container in that last test. Even on exit 0,
treat an interrupted run as incomplete. Check the files and
verify that this run's processes stopped and released their ports.
Leave any pre-existing Viewer and API running.

The original `view --interactive` can leave the Xvfb socket
`/tmp/.X11-unix/X0` after Ctrl-C when the temporary directory is bound.
Use a fresh private scratch directory and check for running processes
before retiring that scratch directory. Never remove shared X11 sockets.
Upstream commands can serve sibling directories, listen on all interfaces
and leave logs in the current directory. Never run them on a shared host
network. Use isolated networking and a dedicated working copy. Prefer
`blobtoolkit-serve` for browser access and `view --plot` for local exports.

**Choose one mode.** `view --plot` uses the local renderer and bypasses
Viewer startup. Otherwise, `--interactive` takes precedence over
`--remote`, which takes precedence over `--local`. For browser
access use `blobtoolkit-serve`. For a static browser export omit all three
session flags and use a fresh, empty `--out` directory. Otherwise a download
can collide with an existing image or an old file can appear to satisfy
the file check. Inspect the new file and the terminal even on exit 0.

* Without `--host`, the browser modes start local services by default.
  An existing endpoint such as `--host http://localhost:8080` needs a
  trusted Viewer and API already reachable from the container. Verify
  both independently. The URL can include the dataset name and parameters.
  At this localhost address with no listener, all three session modes
  exited 1 without an image.
* With a live endpoint, `--local` prints the URL and waits without
  starting another server. This follows from the 4.6.0 code. The existing
  endpoint supplies no new ports for `--remote` to format into an SSH
  command and no child process for `--interactive` to poll. Either error
  can lead straight to a **static export**. Do not rely on getting a
  forwarding command or an interactive session.
* In both tests the default blob plot waited for `blob_save_png` until
  foreground Ctrl-C. Neither wrote an image (launcher 130, direct Docker
  client 0). With `--view snail`, the remote case instead
  wrote `Mini.snail.png` in the working directory. The interactive case
  with `--format svg --out Browser --timeout 12` wrote
  `Browser/Mini.snail.svg`. Both exited 0 after the earlier errors.

For the upstream Firefox export on Docker, keep the network isolated.
Create the output folder first and verify the downloaded file.

```sh
mkdir Browser
TAFFISH_CONTAINER_BACKEND=docker TAFFISH_DOCKER_RUN_ARGS="--network none" \
taf-blobtoolkit blobtools view --timeout 12 --view snail --format svg --out Browser Mini
```

For the bundled Firefox export, adding `--preview length` or `--preview gc`
to `blobtools view --view snail --format svg` can cause a timeout.
With `--timeout 12` or `--timeout 30` for length and `--timeout 30` for gc,
the URL ended in `#Filters`. The CLI waited for `snail_save_svg`, printed
`Timeout waiting for file` and exited 1 without the main SVG or the field
preview. Omit `--preview` as above or use `view --plot --view snail --format svg`
for the main plot alone. Verify the file. Use a positive `--timeout` for
button and file waits. The default 0 can wait indefinitely. Driver startup
and page loads can exceed the specified time.

`blobtools view` accepted `--driver-log PATH` during Firefox SVG export
with Selenium 4.55.0 and a running Viewer. The export succeeded (exit 0),
but no new driver log appeared. A pre-existing log kept its original
contents. Save the terminal output and inspect the image. Use a fresh path
if requesting a log and check it separately. Other drivers were untested.

The bundled Firefox runs with Xvfb and geckodriver. Selenium Manager is
configured for offline use. Chromium and an interactive desktop are external.
On rootless Podman, use standard permissions with `--network none`. Dropping
all capabilities can prevent Firefox from starting. Keep any site security
requirements and use `view --plot` if browser export is unavailable.

In a contained SIF, Firefox needs a writable home and working `localhost`
resolution. A read-only home can stall driver startup beyond `--timeout`.
For a dedicated offline run, use a fresh private work directory and a
loopback-only hosts file. The `env` command sets HOME **inside** the isolated
container. Only use `/tmp` this way with a fresh, private temporary mount.

```sh
scratch=$(mktemp -d "$PWD/browser.XXXXXXXX")
printf '127.0.0.1 localhost\n' > "$scratch/hosts"
mkdir Browser
TAFFISH_CONTAINER_BACKEND=apptainer \
TAFFISH_APPTAINER_RUN_ARGS="--net --network none --no-mount bind-paths --workdir $scratch --containall --bind $scratch/hosts:/etc/hosts:ro" \
taf-blobtoolkit env HOME=/tmp blobtools view --timeout 12 --view snail --format svg --out Browser Mini
```

Use a simple path without spaces and check `Browser/Mini.snail.svg`.
The non-interactive `blobtools view --out` export can exit 0 with a valid
SVG and still leave a stale `/tmp/.X11-unix/X0` socket path and extracted
`pkg-*` files. They persist with a bound `/tmp` on Docker or Podman and
with the private Apptainer `--workdir` and `HOME=/tmp` above. Browser caches
can also remain. These are separate from the helper's temporary files.
Use fresh private scratch per run. Keep source data and exports outside it.
Check the image, confirm that the container and its browser and Xvfb
processes have stopped and the socket no longer accepts connections.
Remove only this run's verified scratch files. Leave shared X11 paths and
unrecognized files alone.

## Inputs and Outputs

### Inputs and external resources

Use matching project inputs. Prepare BUSCO, Compleasm, alignment and
BLAST/DIAMOND outputs with the producing tools. Consult
`taf-blobtoolkit blobtools add --help` for the expected columns and
`--hits-cols` overrides. Obtain the [NCBI taxonomy archive](https://ftp.ncbi.nlm.nih.gov/pub/taxonomy/new_taxdump/)
that matches the identifiers in the hits. Keep the source date, archive
checksum and database provenance with your project. Check the provider's
checksum before unpacking `nodes.dmp`, `names.dmp` and `taxidlineage.dmp`.
Keep each snapshot in its own directory. A corrupt cache can stop import.
Discard partial outputs and parse the matching dump in a fresh directory.
An existing `taxdump.json` is reused,
even if source files have changed. Use an empty cache directory with the
correct source files when changing versions. Parsing real dumps may require
substantial memory and storage.

The working directory is mounted by the launcher. For external files,
use simple absolute paths and add a read-only bind. For example,
set `TAFFISH_DOCKER_RUN_ARGS="-v /data/ref:/ref:ro"` or
`TAFFISH_PODMAN_RUN_ARGS="-v /data/ref:/ref:ro"`. For Apptainer set
`TAFFISH_APPTAINER_RUN_ARGS="--bind /data/ref:/ref:ro"`.
Use `--taxdump /ref` with a matching pre-parsed cache or stage a private
writable copy for initial parsing. Keep output files on writable mounts.

There is no implicit database download for these local examples. Public
services, external link checks and optional installers can require network
access. The image excludes BUSCO lineages, reference sequence databases,
public datasets and the production [Nextflow pipeline](https://pipelines.tol.sanger.ac.uk/blobtoolkit).
Resource licenses and access terms belong to the respective providers.
The project determines the matching data release. No default taxonomy,
analysis threshold or scientific acceptance criterion is selected.

## Technical Details

Release: [v4.6.0-r1](https://github.com/taffish/blobtoolkit/tree/v4.6.0-r1) · [Package manifest](https://github.com/taffish/blobtoolkit/blob/04ef0c2e673a132eb46d9376b187f7cb6a8eccee/taffish.toml) · Image: `ghcr.io/taffish/blobtoolkit:4.6.0-r1`

<details>
<summary>Package overview</summary>

Use the [BlobToolKit](https://blobtoolkit.genomehubs.org/) CLI to create and
inspect a BlobDir, select records, export a table or plot, and open one local
dataset in a browser. The TAFFISH tool `blobtoolkit` provides the command
`taf-blobtoolkit` and image `ghcr.io/taffish/blobtoolkit:4.6.0-r1`.

**Protect the original.** Use a new, dedicated output directory for each run.
Keep backups elsewhere. In 4.6.0, a failed replacement can already have
removed files, and a filter that exits successfully can keep every record.
See [File safety](#file-safety) before modifying a dataset.

</details>

<details>
<summary>Running from source</summary>

### Running from source

With the matching image available, use the built launcher from the project
root. Development-mode `taf run` can buffer service output until interruption.

```sh
taf check
taf build
taf check
tool=target/taf-blobtoolkit-v4.6.0-r1
"$tool" blobtools create --fasta assembly.fa Mini
TAFFISH_CONTAINER_BACKEND=docker \
TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8801:8080 -p 127.0.0.1:8802:8000" \
"$tool" blobtoolkit-serve --host-port 8801 --host-api-port 8802 Mini
```

</details>

<details>
<summary>Versions, platforms and checks</summary>

The CLI, `btk` and Host come from [tag 4.6.0](https://github.com/genomehubs/blobtoolkit/tree/4.6.0),
commit `d50f420f1616520f7a2de02907eae02819fabd8c`.
Both main version commands report `blobtoolkit v4.6.0`.
The optional Host is built from the same source, even though the upstream
`host` extra names 4.5.4. The separate API and Viewer executables come from
[release 4.5.4](https://github.com/genomehubs/blobtoolkit/releases/tag/4.5.4).
The Viewer footer reads 4.5.0. Front-end changes in the 4.6.0 source tree
may be absent from these binaries.

The image targets native `linux/amd64`. The standalone executables are
x86-64. Docker and Podman request this platform and an init process.
Other CPUs require compatible emulation. Use Apptainer on native amd64.

The build pins the base manifest, explicit Conda package archives, extra
wheels, tagged source and executable downloads by digest. Debian bookworm
packages can change. Installed versions and source records are under
`/opt/blobtoolkit/share/doc/blobtoolkit/`. The offline smoke tests check the
CLI, dependencies, a two-record dataset, filter outputs, Compleasm import,
API and Viewer readiness, static script retrieval, interruption and failure. Real browser interaction,
host port forwarding and full data analysis are outside the short smoke tests.

Separate Linux amd64 development runs covered the built launcher on Docker,
rootless Podman and a read-only Apptainer SIF. The offline manifest ran in
five configurations, including non-root read-only Docker and Podman.
Each ran 29 checks. A headless Firefox client opened the local dataset,
toggled Settings and downloaded SVG and PNG. Service tests included
interruption before and after readiness, TERM and component failures.
These checks used artificial data. The client used local forwarding.
Site-specific SSH, firewall and external resource access need a separate
check on the deployment host.

</details>

## License and Citation

TAFFISH packaging: `Apache-2.0`.

Upstream license information: MIT.

TAFFISH packaging uses Apache-2.0. Upstream BlobToolKit uses MIT.
The image includes the upstream notices under
`/opt/blobtoolkit/share/licenses/blobtoolkit/`. See the
[tutorials](https://blobtoolkit.genomehubs.org/blobtools2/blobtools2-tutorials/)
and [Bioconda package](https://anaconda.org/bioconda/blobtoolkit).

* Challis R, Richards E, Rajan J, Cochrane G, Blaxter M. BlobToolKit:
  Interactive quality assessment of genome assemblies. G3, 2020.
  [doi:10.1534/g3.119.400908](https://doi.org/10.1534/g3.119.400908).
* Challis R, Blaxter M. Snail plots are badges of genome assembly quality.
  bioRxiv, 2025. [doi:10.1101/2025.11.20.689594](https://doi.org/10.1101/2025.11.20.689594).

### Citing TAFFISH

Han K et al. [TAFFISH: shell-native command-level reproducibility for bioinformatics](https://doi.org/10.1093/bioinformatics/btag825). *Bioinformatics*. 2026;42(12):btag825.
