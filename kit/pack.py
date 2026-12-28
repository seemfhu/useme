#!/usr/bin/env python3
"""用法：python pack.py [action.json] [Result.html]。只替换模板里的动作数据。"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "Keqing-Motion.html"


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def unique(pairs):
    obj = {}
    for key, value in pairs:
        check(key not in obj, f"重复的 JSON 字段：{key}")
        obj[key] = value
    return obj


def validate(a, names):
    fields = set("format name unit duration poster loop curve events root bones".split())
    check(isinstance(a, dict), "动作最外层必须是对象")
    check(set(a) == fields, f"请核对缺少或多出的字段：{sorted(fields ^ set(a))}")
    check(a["format"] == "keqing.motion/1" and a["unit"] == "frame60", "动作格式或时间单位不匹配")
    check(type(a["loop"]) is bool, "loop 必须是 true 或 false")
    check(a["curve"] in ("smooth", "linear", "step"), "curve 只能是 smooth、linear 或 step")
    end = a["duration"]
    check(type(end) is int and 1 <= end <= 3600, "duration 必须是 1 到 3600 的整数")

    def frame(n, label):
        check(type(n) is int and 0 <= n <= end, f"{label} 必须是 0 到 {end} 的整数帧")

    def title(s, limit, label):
        check(isinstance(s, str) and s.strip() and len(s) <= limit, f"{label} 需为 1 到 {limit} 个字符")

    def track(rows, label):
        check(isinstance(rows, list) and rows, f"{label} 需要至少一个关键帧")
        prev = -1
        for i, row in enumerate(rows):
            key = f"{label}[{i}]"
            check(isinstance(row, list) and len(row) == 4, f"{key} 应为 [帧, x, y, z]")
            frame(row[0], key)
            check(row[0] > prev, f"{key} 的帧号必须严格递增")
            check(all(type(v) in (int, float) and -3600 <= v <= 3600 for v in row[1:]),
                  f"{key} 的坐标或角度必须是 -3600 到 3600 之间的有限数值")
            prev = row[0]

    frame(a["poster"], "poster")
    title(a["name"], 40, "动作名")
    check(isinstance(a["events"], list), "events 必须是数组")
    for i, ev in enumerate(a["events"]):
        key = f"events[{i}]"
        check(isinstance(ev, dict) and set(ev) == {"frame", "name"}, f"{key} 需要且仅有 frame 和 name")
        frame(ev["frame"], key)
        title(ev["name"], 24, key)
    track(a["root"], "root")
    check(isinstance(a["bones"], dict), "bones 必须是对象")
    for name, channels in a["bones"].items():
        check(name in names, f"未知骨骼：{name}，请核对大小写")
        check(isinstance(channels, dict) and channels and set(channels) <= {"r", "p"},
              f"{name} 只接受 r 和 p，至少提供一条轨道")
        for channel, rows in channels.items():
            track(rows, name + "." + channel)


def embed(html, action):
    def block(key):
        tag = f'<script id="{key}" type="application/json">'
        check(html.count(tag) == 1, f"模板必须包含唯一的 {key} 数据段")
        start = html.index(tag) + len(tag)
        stop = html.find("</script>", start)
        check(stop >= 0, f"模板中的 {key} 数据段没有结束标签")
        return start, stop

    i, j = block("rig-names")
    validate(action, set(json.loads(html[i:j])))
    i, j = block("motion")
    data = json.dumps(action, ensure_ascii=False, allow_nan=False, indent=2)
    # 把每个数值关键帧压到一行。只匹配实际换行，字符串内容不受影响。
    data = re.sub(r"\[\n[ +\-\d.,eE\n]+\]", lambda m: "".join(m[0].split()), data)
    for ch in "<>&":
        data = data.replace(ch, f"\\u{ord(ch):04x}")
    return html[:i] + "\n" + data + "\n" + html[j:]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path, default=HERE / "action.json")
    parser.add_argument("out", nargs="?", type=Path, default=HERE / "Result.html")
    args = parser.parse_args()
    check(args.out.suffix.lower() == ".html", "输出文件名需以 .html 结尾")
    check(not args.out.exists() or not args.out.samefile(TEMPLATE), "禁止覆盖原模板，请改用其他文件名")
    action = json.loads(args.source.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    result = embed(TEMPLATE.read_bytes().decode("utf-8"), action)
    args.out.write_bytes(result.encode("utf-8"))
    print(f"已生成 {args.out}，只需交付这份 HTML。")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RecursionError) as exc:
        sys.exit(f"生成失败：{exc}")
