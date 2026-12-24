# -*- coding: utf-8 -*-
"""Add new skin files to packaging/template.xml and rebuild the Ares MPE1.

Scans the skin tree (Ares/) and appends a SkinFiles FileItem for every file
whose %Skin%\\Ares\\<rel> destination is not in the manifest yet. Existing
entries are left untouched. Then runs MpeIndex (packaging/ as working
directory, because LocalFileName paths are relative to it) and packages the
result with tools/package.py.

Usage:
  python tools/update_package.py --version 1.4.1.0 [--output dist/Ares-1.4.1.0-MP139.mpe1]
"""
from __future__ import annotations

import argparse
import copy
import os
import subprocess
import sys
import uuid
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACKAGING = os.path.join(ROOT, "packaging")
TEMPLATE = os.path.join(PACKAGING, "template.xml")
INDEXED = os.path.join(PACKAGING, "indexed.xml")
INDEXER = os.path.join(ROOT, "_incoming", "mpe", "MpeIndex.exe")
SKIN_DIR = os.path.join(ROOT, "Ares")
DEST_PREFIX = "%Skin%\\Ares\\"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True)
    parser.add_argument("--output", default=None)
    args = parser.parse_args()
    output = args.output or os.path.join(ROOT, "dist", "Ares-%s-MP139.mpe1" % args.version)

    tree = ET.parse(TEMPLATE)
    root = tree.getroot()

    ver = root.find("GeneralInfo/Version")
    for key, value in zip(("Major", "Minor", "Build", "Revision"), args.version.split(".")):
        ver.find(key).text = value

    groups = root.findall("./Groups/Items/GroupItem")
    skin_group = next(g for g in groups if g.get("Name") == "SkinFiles")
    container = skin_group.find("./Files/Items")
    # Drop duplicate destinations (keep the first entry; e.g. SkinSettings.xml
    # is listed once as NeverOverwrite from SkinSetting\\ and must not be
    # overwritten by a second AlwaysOverwrite entry from Ares\\).
    seen = set()
    duplicates = 0
    for g in groups:
        cont = g.find("./Files/Items")
        for it in list(cont.findall("FileItem")):
            d = (it.findtext("DestinationFilename") or "").replace("/", "\\").lower()
            if d in seen:
                cont.remove(it)
                duplicates += 1
            else:
                seen.add(d)
    if duplicates:
        print("duplicate destinations removed:", duplicates)

    present = {(it.findtext("DestinationFilename") or "").replace("/", "\\").lower()
               for g in groups for it in g.findall("./Files/Items/FileItem")}
    base_item = None
    for it in container.findall("FileItem"):
        if (it.findtext("UpdateOption") or "") == "AlwaysOverwrite":
            base_item = it
            break
    if base_item is None:
        sys.exit("no AlwaysOverwrite FileItem in SkinFiles group")

    added = []
    for dirpath, _, filenames in os.walk(SKIN_DIR):
        for fname in sorted(filenames):
            path = os.path.join(dirpath, fname)
            rel = os.path.relpath(path, SKIN_DIR).replace(os.sep, "\\")
            dest = DEST_PREFIX + rel
            if dest.lower() in present:
                continue
            item = copy.deepcopy(base_item)
            item.find("UpdateOption").text = "AlwaysOverwrite"
            item.find("LocalFileName").text = "..\\Ares\\" + rel
            item.find("ZipFileName").text = (
                "Installer{CopyFile}\\" + "{" + str(uuid.uuid5(uuid.NAMESPACE_URL, rel)) + "}-" + fname)
            item.find("DestinationFilename").text = dest
            container.append(item)
            present.add(dest.lower())
            added.append(rel)

    tree.write(TEMPLATE, encoding="utf-8", xml_declaration=True)
    print("template entries added:", len(added))

    if not os.path.isfile(INDEXER):
        sys.exit("missing indexer: %s" % INDEXER)
    result = subprocess.run([INDEXER, "template.xml", "indexed.xml"],
                            capture_output=True, text=True, cwd=PACKAGING)
    if result.returncode != 0 or not os.path.isfile(INDEXED):
        sys.exit("MpeIndex failed rc=%s %s %s" % (result.returncode, result.stdout, result.stderr))
    print(result.stdout.strip())

    result = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "package.py"),
                             "--output", output], capture_output=True, text=True, cwd=ROOT)
    print(result.stdout.strip())
    if result.returncode != 0:
        sys.exit("package.py failed rc=%s %s" % (result.returncode, result.stderr))


if __name__ == "__main__":
    main()
