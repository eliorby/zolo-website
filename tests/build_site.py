#!/usr/bin/env python3
"""Build the published site: copy the files site-files.txt lists, and nothing else, into a directory.

    python3 tests/build_site.py DEST                       # DEST must be missing or empty
    python3 tests/build_site.py --check-archive ARCHIVE    # ARCHIVE: the tar the upload action packed from DEST

site-files.txt (repository root) is the complete list of what https://zolo-deals.com serves: one path per
line, relative to the repository root; blank lines and lines starting with # are skipped. The deploy
workflow (.github/workflows/deploy-pages.yml) uploads DEST as the GitHub Pages artifact, so a file the
list does not name is not published. It then runs --check-archive on the archive it uploaded, which fails
unless that archive holds exactly the listed files. The quality gate (tests/check_site.py) checks the list
and runs on a build made by build_site(). Standard library only.
"""
import os
import posixpath
import shutil
import sys
import tarfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
LIST_NAME = "site-files.txt"


def published_files(root=ROOT):
    """The listed paths, in the order the list gives them."""
    files = []
    for number, line in enumerate((Path(root) / LIST_NAME).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        p = PurePosixPath(line)
        if line != line.strip() or line != p.as_posix() or line == "." or p.is_absolute() or ".." in p.parts or "\\" in line:
            raise ValueError("%s line %d is not a plain relative path: %r" % (LIST_NAME, number, line))
        files.append(line)
    return files


def build_site(dest, root=ROOT):
    """Copy every listed file to the same relative path under dest. Returns the list."""
    root = Path(root).resolve()
    dest = Path(dest)
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        raise ValueError("%s exists and is not an empty directory" % dest)
    files = published_files(root)
    if not files:
        raise ValueError("%s lists no file" % LIST_NAME)
    for rel in files:
        src = root / rel
        # a regular file of the repository, reached through no symbolic link (a Pages artifact holds none)
        if src.resolve() != src or not src.is_file():
            raise ValueError("%s names %s, which is not a regular file in the repository" % (LIST_NAME, rel))
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, target)
    # readable files and searchable directories whatever the umask: Pages rejects an artifact without them
    for folder, _, names in os.walk(dest):
        os.chmod(folder, 0o755)
        for name in names:
            os.chmod(os.path.join(folder, name), 0o644)
    return files


def check_archive(archive, root=ROOT):
    """Check a Pages artifact (the tar that actions/upload-pages-artifact packs) against the list: it must hold
    every listed file with the repository's bytes, and nothing else but directories. Returns the list."""
    root = Path(root).resolve()
    files = published_files(root)
    packed = {}
    with tarfile.open(archive) as tar:
        for member in tar:
            if member.isdir():
                continue
            if not member.isfile():
                raise ValueError("%s holds %s, which is neither a regular file nor a directory" % (archive, member.name))
            packed[posixpath.normpath(member.name)] = tar.extractfile(member).read()
    missing, extra = sorted(set(files) - set(packed)), sorted(set(packed) - set(files))
    if missing or extra:
        raise ValueError("%s does not hold exactly the files %s lists (missing: %s; not listed: %s)"
                         % (archive, LIST_NAME, missing, extra))
    changed = [f for f in files if packed[f] != (root / f).read_bytes()]
    if changed:
        raise ValueError("%s holds files whose bytes differ from the repository's: %s" % (archive, changed))
    return files


def main(argv):
    check = len(argv) == 2 and argv[0] == "--check-archive"
    if not check and (len(argv) != 1 or argv[0].startswith("-")):
        print("usage: python3 tests/build_site.py DEST | --check-archive ARCHIVE", file=sys.stderr)
        return 2
    try:
        files = check_archive(argv[1]) if check else build_site(argv[0])
    except (OSError, ValueError, tarfile.TarError) as e:
        print("build_site: %s" % e, file=sys.stderr)
        return 1
    if check:
        print("%s holds exactly the %d files %s lists" % (argv[1], len(files), LIST_NAME))
    else:
        print("Built %d files from %s into %s" % (len(files), LIST_NAME, argv[0]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
