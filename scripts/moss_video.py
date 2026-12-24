#!/usr/bin/env python3
"""Generate a video with MOSS-MOVA-1.1 (limited-time 0 credits).
Usage: MOSS_API_KEY=... python3 moss_video.py --prompt "..." [--first-frame img.jpg] [--duration 12] [--out out.mp4]
"""
import argparse, json, os, sys, time, urllib.request, urllib.error, uuid

def req(key, method, url, payload=None):
    r = urllib.request.Request(url, data=json.dumps(payload).encode() if payload else None,
        method=method, headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=120) as x: return x.status, json.loads(x.read())
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:2000]

def upload(key, path):
    b = "----" + uuid.uuid4().hex; data = open(path, "rb").read()
    body = (f'--{b}\r\nContent-Disposition: form-data; name="purpose"\r\n\r\nuser_data\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="first.jpg"\r\n'
            f'Content-Type: image/jpeg\r\n\r\n').encode() + data + f"\r\n--{b}--\r\n".encode()
    r = urllib.request.Request("https://api.mosi.cn/v1/files", data=body, method="POST",
        headers={"Authorization": f"Bearer {key}", "Content-Type": f"multipart/form-data; boundary={b}"})
    return json.loads(urllib.request.urlopen(r, timeout=120).read())["id"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt"); ap.add_argument("--prompt-file")
    ap.add_argument("--first-frame"); ap.add_argument("--duration", type=int, default=12)
    ap.add_argument("--resolution", default="768p"); ap.add_argument("--ratio", default="16:9")
    ap.add_argument("--out", default="out.mp4")
    a = ap.parse_args()
    key = os.environ.get("MOSS_API_KEY") or sys.exit("Set MOSS_API_KEY first (register at platform.moss.cn)")
    prompt = a.prompt or open(a.prompt_file).read()
    content = [{"type": "text", "text": prompt[:2048]}]
    if a.first_frame:
        content.append({"type": "file", "file_id": upload(key, a.first_frame), "role": "first_frame"})
    payload = {"model": "moss-mova-1.1", "content": content, "duration": a.duration,
               "resolution": a.resolution, "ratio": a.ratio, "watermark": False}
    for attempt in range(40):
        s, res = req(key, "POST", "https://api.mosi.cn/v1/videos/generations", payload)
        print("submit", s, flush=True)
        if s < 400: break
        time.sleep(60)
    else: sys.exit("submit failed: " + str(res))
    tid = res["id"]
    for i in range(180):
        time.sleep(10)
        s, res = req(key, "GET", f"https://api.mosi.cn/v1/generations/{tid}")
        st = res.get("status") if isinstance(res, dict) else res
        print(i, st, flush=True)
        if st == "succeeded":
            urllib.request.urlretrieve(res["content"]["video_url"], a.out)
            print("DONE", a.out); return
        if st in ("failed", "expired", "cancelled"):
            sys.exit(str(res))

if __name__ == "__main__":
    main()
