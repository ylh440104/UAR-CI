import base64, json, os, urllib.request

try:
    tok = os.environ["GH_TOKEN"]
    api = "https://api.github.com/repos/ylh440104/UAR-CI/contents/progress.log"
    hdr = {"Authorization": "token " + tok,
           "Accept": "application/vnd.github+json",
           "Content-Type": "application/json"}
    data = open("qemu.log", "rb").read()[-3000:]
    sha = None
    try:
        r = urllib.request.urlopen(urllib.request.Request(api, headers=hdr), timeout=30)
        sha = json.load(r)["sha"]
    except Exception:
        pass
    body = {"message": "progress", "content": base64.b64encode(data).decode()}
    if sha:
        body["sha"] = sha
    urllib.request.urlopen(urllib.request.Request(api, data=json.dumps(body).encode(), method="PUT", headers=hdr), timeout=30)
except Exception:
    pass
