#!/usr/bin/env python3
"""Draw the sections a reference does not show, in the reference's own style.

Reads originals/<look>/mocks.json: a list of {"name", "prompt", "refs": [paths from
originals/], "size"?}. Sends the reference pictures with the prompt and keeps the
drawing in originals/<look>/mock-<name>.png. A drawing is a guide for the build,
never a picture of the site. Skips drawings that already exist.

    python3 tools/gen_sections.py 5-titan
"""
import base64, json, pathlib, sys, urllib.request, uuid
from concurrent.futures import ThreadPoolExecutor

from gen_images import API, ROOT, key, newest_model


def post(fields, files):
    edge = uuid.uuid4().hex
    body = b""
    for name, value in fields.items():
        body += f'--{edge}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{value}\r\n'.encode()
    for path in files:
        kind = "image/png" if path.suffix == ".png" else "image/jpeg"
        body += (f'--{edge}\r\nContent-Disposition: form-data; name="image[]"; filename="{path.name}"\r\n'
                 f"Content-Type: {kind}\r\n\r\n").encode() + path.read_bytes() + b"\r\n"
    body += f"--{edge}--\r\n".encode()
    req = urllib.request.Request(API + "/images/edits", data=body, headers={
        "Authorization": f"Bearer {key()}", "Content-Type": f"multipart/form-data; boundary={edge}"})
    with urllib.request.urlopen(req, timeout=900) as r:
        return json.load(r)


def one(look, item, model):
    out = ROOT / "originals" / look / f"mock-{item['name']}.png"
    if out.exists():
        return f"have {look}/{out.name}"
    fields = {"model": model, "prompt": item["prompt"], "size": item.get("size", "1024x1536"),
              "quality": "high", "n": "1"}
    try:
        data = post(fields, [ROOT / "originals" / r for r in item["refs"]])["data"][0]["b64_json"]
    except Exception as e:  # report and go on; a rerun retries only the missing ones
        detail = e.read().decode()[:300] if hasattr(e, "read") else str(e)
        return f"FAIL {look}/{item['name']}: {detail}"
    out.write_bytes(base64.b64decode(data))
    return f"ok   {look}/{out.name}"


def main():
    model = newest_model()
    jobs = [(l, it) for l in sys.argv[1:]
            for it in json.loads((ROOT / "originals" / l / "mocks.json").read_text())]
    with ThreadPoolExecutor(4) as pool:
        for line in pool.map(lambda j: one(j[0], j[1], model), jobs):
            print(line, flush=True)


if __name__ == "__main__":
    main()
