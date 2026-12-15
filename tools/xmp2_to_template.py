# -*- coding: utf-8 -*-
"""Ares: Ares.xmp2 -> packaging/template.xml (MpeIndex-Schema), Lokalpfade relativ zu packaging/."""
import os
import xml.etree.ElementTree as ET

ROOT = r"C:\OpenCode\Ares"
SRC = os.path.join(ROOT, "Ares.xmp2")
OUT = os.path.join(ROOT, "packaging", "template.xml")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

tree = ET.parse(SRC)
root = tree.getroot()
print("Kinder:", [c.tag for c in root])
for tag in ("ProjectSettings", "PluginDependencies", "IsSkin"):
    el = root.find(tag)
    if el is not None:
        root.remove(el)

ver = root.find("GeneralInfo/Version")
for k, v in zip(("Major", "Minor", "Build", "Revision"), (1, 4, 0, 999)):
    e = ver.find(k)
    if e is None:
        e = ET.SubElement(ver, k)
    e.text = str(v)

v = root.find("Version")
if v is not None:
    v.text = "2.0"

for dep in root.findall("./Dependencies/Items/DependencyItem"):
    if (dep.findtext("Type") or "") == "MediaPortal":
        mv = dep.find("MinVersion")
        for k, val in zip(("Major", "Minor", "Build", "Revision"), (1, 4, 0, 0)):
            mv.find(k).text = str(val)
        xv = dep.find("MaxVersion")
        for k in ("Major", "Minor", "Build", "Revision"):
            xv.find(k).text = "*"
        dep.find("WarnOnly").text = "true"

n = 0
missing = []
for el in root.iter("LocalFileName"):
    t = (el.text or "").replace("/", "\\")
    if t and not t.startswith(".."):
        new = "..\\" + t
        el.text = new
        n += 1
    p = os.path.normpath(os.path.join(os.path.dirname(OUT), (el.text or "").replace("\\", os.sep)))
    if not os.path.exists(p):
        missing.append(el.text)
print("LocalFileName umgeschrieben:", n, "| fehlend:", len(missing), missing[:8])

ET.ElementTree(root).write(OUT, encoding="utf-8", xml_declaration=True)
print("geschrieben:", OUT)
