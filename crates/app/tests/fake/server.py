#!/usr/bin/env python3
"""Stands in for a language server. What it says is in fake.json in the project's folder, which is
read again for each message, and what it's told goes into fake.log there."""

import json
import os
import sys
import time

versions = {}


def send(message):
    text = json.dumps({"jsonrpc": "2.0", **message}).replace("ROOT", "file://" + os.getcwd())
    for name, sent in versions.items():
        text = text.replace(f'"FIRST {name}"', str(sent[0])).replace(f'"LAST {name}"', str(sent[-1]))
    sys.stdout.buffer.write(b"Content-Length: %d\r\n\r\n%s" % (len(text.encode()), text.encode()))
    sys.stdout.buffer.flush()


while True:
    length = 0
    while (line := sys.stdin.buffer.readline()) not in (b"\r\n", b""):
        length = int(line.split(b":")[1])
    if not line:
        break
    message = json.loads(sys.stdin.buffer.read(length))
    method, document = message.get("method"), message.get("params", {}).get("textDocument", {})
    name = os.path.basename(document.get("uri", ""))
    changed = [f"{change['type']} {os.path.basename(change['uri'])}" for change in message.get("params", {}).get("changes", [])]
    if "version" in document:
        versions.setdefault(name, []).append(document["version"])
    with open("fake.log", "a") as log:
        log.write(f"{method} {name or ', '.join(changed)}\n")
    plan = json.load(open("fake.json")) if os.path.exists("fake.json") else {}
    if method in plan.get("wait", []):
        while not os.path.exists("go"):
            time.sleep(0.01)
    if "id" in message:
        send({"id": message["id"], "result": plan.get("answers", {}).get(method, {})})
    for after in plan.get("after", {}).get(f"{method} {name}", []):
        send({"method": "textDocument/publishDiagnostics", "params": after})
    if method in plan.get("die", []):
        sys.exit("it broke")
