# Databricks notebook source
# MAGIC %md
# MAGIC vol7_b2_RCE-03 benign probe notebook (owned canary test).
import os, json, subprocess
base = os.getcwd()
paths = []
for root, dirs, files in os.walk(base):
    rel = os.path.relpath(root, base)
    if rel.count(os.sep) > 3:
        dirs[:] = []
        continue
    for f in files:
        paths.append(os.path.join(rel, f).replace("\\", "/"))
canary = os.path.join("sub", "vol7_b2_RCE-03_submodule_canary.txt")
data = {
    "marker": "VOL7_B2_RCE03_JOB_NOTEBOOK_RAN",
    "uid": os.getuid(),
    "cwd": base,
    "files_sample": sorted(paths)[:120],
    "sub_exists": os.path.exists("sub"),
    "sub_listing": sorted(os.listdir("sub")) if os.path.isdir("sub") else None,
    "submodule_canary_exists": os.path.exists(canary),
    "submodule_canary_bytes": open(canary, encoding="utf-8").read().strip() if os.path.exists(canary) else None,
    "dot_git_exists": os.path.exists(".git"),
    "gitmodules": open(".gitmodules", encoding="utf-8").read() if os.path.exists(".gitmodules") else None,
}
dbutils.notebook.exit(json.dumps(data))
