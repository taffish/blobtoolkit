taf-blobtoolkit 4.5.5-r1

TAFFISH wrapper for BlobToolKit BlobTools2. The primary upstream command is
blobtools, used for genome assembly QC BlobDir creation, filtering,
validation, and local viewer/plot commands.

Usage:
  taf-blobtoolkit --help
  taf-blobtoolkit --version
  taf-blobtoolkit --compile
  taf-blobtoolkit blobtools [subcommand] [args...]
  taf-blobtoolkit btk [command] [args...]
  taf-blobtoolkit helper-command [args...]

Wrapper options:
  --help       Show this TAFFISH help text.
  --version    Show the TAFFISH package version.
  --compile    Print generated shell code instead of running it.
  --           Stop TAFFISH wrapper option parsing.

Recommended upstream command:
  taf-blobtoolkit blobtools ...

Common commands:
  taf-blobtoolkit blobtools --version
  taf-blobtoolkit blobtools --help
  taf-blobtoolkit blobtools create --help
  taf-blobtoolkit blobtools filter --help
  taf-blobtoolkit blobtools validate --help
  taf-blobtoolkit btk --version
  taf-blobtoolkit btk blobtools --help

Create a small BlobDir from an assembly FASTA:
  taf-blobtoolkit blobtools create --fasta assembly.fa AssemblyBlobDir

Add common data types to an existing BlobDir. --busco accepts supported BUSCO
and Compleasm full-table output:
  taf-blobtoolkit blobtools add --busco full_table.tsv AssemblyBlobDir
  taf-blobtoolkit blobtools add --cov reads.bam AssemblyBlobDir
  taf-blobtoolkit blobtools add --hits blast.tsv --taxdump taxdump/ AssemblyBlobDir

Filter and export:
  taf-blobtoolkit blobtools filter \
    --param length--Min=1000000 \
    --table table.tsv \
    AssemblyBlobDir

  taf-blobtoolkit blobtools filter \
    --param length--Min=1000000 \
    --output AssemblyBlobDir.long \
    AssemblyBlobDir

Validate:
  taf-blobtoolkit blobtools validate AssemblyBlobDir
  taf-blobtoolkit blobtools validate --basic AssemblyBlobDir

Local viewer and plots:
  blobtools view and blobtools host are available, but the upstream host
  package is deprecated and needs the bundled 4.5.0 API/viewer binaries.
  The upstream tag is 4.5.5, while blobtools and btk report 4.5.4 because that
  is the version declared in the tagged Python source.

  Start a local viewer by mapping the viewer/API port range:
    TAFFISH_CONTAINER_BACKEND=docker \
    TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8000-8099:8000-8099" \
    taf-blobtoolkit blobtools view --local AssemblyBlobDir

  For a remote server, keep ports bound to localhost and tunnel:
    ssh -L 8000:127.0.0.1:8000 -L 8001:127.0.0.1:8001 user@server

Command mode:
  The wrapper keeps automatic command mode. A first non-option argument can run
  any executable in the container, for example:
    taf-blobtoolkit btk --version
    taf-blobtoolkit python -c 'import blobtools; print(blobtools.__version__)'

Platform:
  Native container platform is linux/amd64. Docker and Podman runs request
  --platform linux/amd64 from this app. On arm64 hosts this is emulation, not
  native arm64 support.

Boundaries:
  This app packages BlobTools2 CLI plus local host/viewer support. It does not
  bundle BUSCO lineages, NCBI nt, UniProt, taxonomy databases, read datasets,
  the public hosted BlobToolKit service, or the full production Nextflow
  pipeline. Use the upstream sanger-tol/blobtoolkit pipeline for full analyses.

Docs:
  https://blobtoolkit.genomehubs.org/
  https://blobtoolkit.genomehubs.org/blobtools2/blobtools2-tutorials/
  https://pipelines.tol.sanger.ac.uk/blobtoolkit
  https://github.com/genomehubs/blobtoolkit/tree/4.5.5
