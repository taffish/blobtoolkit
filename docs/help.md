taf-blobtoolkit 4.6.0-r1   Use blobtools for files and plots, blobtoolkit-serve for local browsing.
  taf-blobtoolkit --help
  taf-blobtoolkit blobtools --help
  taf-blobtoolkit blobtools --version
Keep blobtools before subcommands. Even after --, the first word can select a
program. Use trusted names without shell metacharacters. Retain inner quotes
for spaces, as in taf-blobtoolkit blobtools validate --basic "'Case With Spaces/Demo'".
btk -h and btk --help print one usage line to stderr only (exit 1). Run taf-blobtoolkit btk
for btk help on stdout (exit 1). Use taf-blobtoolkit btk blobtools --help for BlobTools (exit 0).
Bare btk blobtools prints help to stdout (exit 1). The child has the same file and network risks.
Ctrl-C on btk blobtools host can print KeyboardInterrupt (130). Check that both services stopped.
Local files
  taf-blobtoolkit blobtools create --fasta assembly.fa Mini
  taf-blobtoolkit blobtools validate --basic Mini
  taf-blobtoolkit blobtools filter --param length--Min=20 --table table.tsv Mini
  taf-blobtoolkit blobtools filter --param length--Min=20 --output Long Mini
  taf-blobtoolkit blobtools view --plot --view snail --format svg Mini
Mini contains meta.json and field JSON files. Full validation also needs
assembly and taxon metadata. Check table.tsv, Long and Mini.snail.svg.
validate --example requires a path. It checks your file or the directory's meta.json first.
If missing, it tries the absent FXWY01 example (NOT VALID, exit 1). Use validate --basic Mini.
Protect originals in 4.6.0   Work on disposable writable copies. Keep inputs and backups outside the target.
Failed create can leave an empty directory. Reusing a target can mix old lengths with a new span. Rebuild in
a new directory even if --basic says VALID. With replace, add --replace or create --replace, combining
--meta with --fasta or --bed can delete non-hidden files BEFORE checking input, even on failure.
Without reads metadata remove can fail. With incomplete axes even a missing field or group removal can
delete *.??g logs and images. Changed fields can drop CHECKSUM and summary.json. Even --all may leave
IDs. Rebuild instead. Repeated add --key can turn a value into a list. Recheck meta.json.
Read-only create, add, filter --table or --output can exit 0 with no writes. Verify all files. Use new
paths. Overlap can mix old and new data, replace source records or truncate inputs even on error. Zero
matches may leave a header or a failed partial BlobDir. Discard partial results. To avoid a duplicate
ID column, omit identifiers from --table-fields.
Filter --list or an unknown --param field can keep all rows. Verify IDs and
counts. For ID lists use --json ids.json with {"identifiers":["contig_alpha"]}.
Add external results to a working copy
  taf-blobtoolkit blobtools add --busco full_table.tsv Mini
  taf-blobtoolkit blobtools add --cov reads.bam Mini
  taf-blobtoolkit blobtools add --hits hits.tsv --taxdump taxdump/ Mini
Use BUSCO or Compleasm tables. Unpack matching NCBI new_taxdump nodes.dmp,
names.dmp and taxidlineage.dmp into a fresh taxdump/ per release. A stale
taxdump.json is reused. Rebuild a bad cache separately. Pipeline is external.
Use a sorted BAM copy with matching .bam.csi. For add --cov, SAM tests aborted (134 directly, 250 via btk blobtools).
BAI alone or CRAM can lead to a missing CSI deletion error. Unindexed writable BAM can get a temporary CSI.
Filter --fastq --cov rejects SAM, works with BAI or CRAI and may leave a new BAM CSI. Both commands can create
or rewrite CRAI and abort (134) on read-only unindexed BAM or CRAM. Read-only CRAI can warn BamWriteIndex even
on success. Verify exported reads. Protect indexes separately and check outputs and files beside the input.
Avoid headerless --bed. Create, add and replace can skip row one or zero a length. --beddir can select
TSV instead or fail. Use headed --bedtsv or --bedtsvdir with full lengths on a copy. Short intervals
can reset span. Discard on ID, position, length or span mismatch even if --basic says VALID. Create
--blobdb alone can fail in a new directory. Supply matching --fasta.
For create, add and replace, normal --link tests need an approved, reachable service.
By default --link can send the first ID in an {id} URL. A failed request can return 0 with no link.
Use --skip-link-test for offline entry and check links. Like position.* keys, it saves without a request.
Private browser session   Create Mini first. Use a flat BlobDir with a simple name and no links.
No login or TLS. Use both ports on a trusted private host. Use blobtoolkit-serve --help. It has no -v.
Docker
  TAFFISH_CONTAINER_BACKEND=docker \
  TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8801:8080 -p 127.0.0.1:8802:8000" \
  taf-blobtoolkit blobtoolkit-serve --host-port 8801 --host-api-port 8802 Mini
Podman
  TAFFISH_CONTAINER_BACKEND=podman \
  TAFFISH_PODMAN_RUN_ARGS="-p 127.0.0.1:8801:8080 -p 127.0.0.1:8802:8000" \
  taf-blobtoolkit blobtoolkit-serve --host-port 8801 --host-api-port 8802 Mini
For either remote host, forward both ports on your own computer
  ssh -N -L 127.0.0.1:8801:127.0.0.1:8801 -L 127.0.0.1:8802:127.0.0.1:8802 user@server
Apptainer on a Linux server   Use a short private path without spaces.
If isolation or SSH socket forwarding is unavailable, use Docker on a private host.
  relay=$(mktemp -d "$PWD/relay.XXXXXXXX")
  TAFFISH_CONTAINER_BACKEND=apptainer \
  TAFFISH_APPTAINER_RUN_ARGS="--net --network none --bind $relay:$relay" \
  taf-blobtoolkit blobtoolkit-serve --host-port 8801 --host-api-port 8802 \
    --socket-dir "$relay/session" Mini
Run the printed SSH command on your computer, replacing user@server.
Wait for ready. Open http://127.0.0.1:8801/view/Mini/dataset/Mini/snail
Cookie and analytics scripts may return HTML and fail. Avoid those features.
Viewer 4.5.4 (footer 4.5.0) can show or download snail instead of cumulative
without hits. Blob can fall back to snail or cumulative, or go blank with
coverage alone. Check the actual plot, IDs and file. Supply hits and coverage.
CLI view --plot has separate rules. Blob without a y axis can abort (134). Via btk blobtools the
same error gave 250. Check stderr and files. Use snail for basic data. Firefox export needs writable
HOME and localhost. Match --port and --api-port to the mappings. Press Ctrl-C to stop the helper.
Check for cleanup errors. Leave unknown logs and Viewer files untouched.
Raw host (deprecated) and view can expose siblings on all interfaces. Avoid shared host networks. Raw view
--local can buffer its URL until exit. Raw view --interactive can leave /tmp/.X11-unix/X0 in a bound /tmp.
Raw view --out can leave X0 and pkg files even with a good SVG and exit 0 in a bound /tmp or Apptainer
--workdir with HOME=/tmp. Use fresh private scratch away from inputs and exports. Verify the plot, stopped
processes and inactive socket. Remove only this run's known files. Avoid shared paths.
Browser modes start locally by default. For --host use a trusted, reachable Viewer and API. With no listener at
http://localhost:8080 all session modes exited 1. With a live Viewer, --local prints a URL and waits without a new server.
--remote can fail on port formatting and --interactive on poll. Both can then export. Default blob waited until Ctrl-C
with no plot. With --view snail they wrote PNG or SVG and exited 0. Browse with blobtoolkit-serve. For export omit
session flags, use an empty private --out to avoid overwrites and verify new files. In blobtools view tests with local
startup or a live Viewer, foreground Ctrl-C gave 130 at the launcher and 0 at the direct Docker client. Sending SIGINT
only to the container gave 0 at both for --local. Via btk blobtools view both gave 130 on Ctrl-C and on container-only
SIGINT (--local with a live --host). Even on exit 0, check files, processes and ports. Leave existing services running.
In Firefox SVG exports with a live Viewer and Selenium 4.55.0, view --driver-log created no log and left an old one intact.
Keep console output even on exit 0. Other drivers are untested. In Firefox, blobtools view --view snail --format svg with
--preview length or --preview gc can time out (exit 1) with no main SVG or preview. Omit --preview for just the main plot.
Set --timeout above 0 for button and file waits (default 0 can wait forever). Driver startup and page loads can take longer.
Use linux/amd64. Other CPUs need emulation. Use native amd64 for Apptainer.
