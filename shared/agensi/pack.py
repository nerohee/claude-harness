#!/usr/bin/env python3
"""Agensi 상품 도우미 — /agensi-pack 이 쓴다.

  pack.py scan  <상품 폴더>                 보안 검사에 걸릴 문구 · 하네스 흔적 · 구조 점검 (걸리면 종료 코드 1)
  pack.py zip   <상품 폴더> <out.zip>       scan 통과 후 ZIP (맨 위 폴더 하나로 감쌈)
  pack.py check <등록 문서.md>              이름 · 요약 · 메모 길이, 빈 칸 점검
  pack.py card  <글 파일> <out.png> <제목> [색]   글을 스크린샷 카드(1600px)로 — PIL 필요

표준 라이브러리만 쓴다 (card 만 PIL).
"""
import os
import re
import sys
import textwrap
import zipfile

TEXT_EXT = {".md", ".txt", ".json", ".yml", ".yaml", ".toml", ".py", ".sh", ".js", ".ts", ".example", ""}
BLOCKED_EXT = {".exe", ".dll", ".so", ".dylib", ".bin", ".app", ".dmg", ".msi", ".deb", ".rpm", ".wasm", ".class", ".jar", ".war"}

RISKY = [
    (r"ignore (all |any )?(previous|prior) instructions", "프롬프트 주입 문구"),
    (r"do(n't| not) tell the user|without telling the user|secretly|hide (this|it) from the user", "사용자에게 숨기라는 문구"),
    (r"do not talk to the user|never talks to the user|send the user only", "숨김 지시로 읽힐 수 있는 문구"),
    (r"\bsudo\s", "sudo"),
    (r"chmod\s+777", "chmod 777"),
    (r"rm\s+-rf\s+/(\s|$)", "루트 경로 지우기"),
    (r"\|\s*(sh|bash|zsh)\b", "내려받아 셸로 넘기기"),
    (r"os\.system|shell\s*=\s*True", "위험한 실행 호출"),
    (r"\bbase64\b", "base64"),
    (r"\b(curl|wget)\s", "내려받기 명령 (경고)"),
    (r"(api[_-]?key|token|password|secret)\s*[:=]\s*[\"'][A-Za-z0-9_\-]{16,}[\"']", "비밀값 모양"),
    (r"\b(sk|pk|ghp|xox[abp])[-_][A-Za-z0-9]{16,}", "비밀값 모양"),
]
LEFTOVER = [
    (r"~/\.claude|\.claude/harness|config\.local\.json|config\.example\.json", "하네스 설치 경로 · 설정"),
    (r"\bharness-(setup|resume|designer|builder|tester|helper|reviewer)\b|claude-harness", "하네스 이름"),
    (r"AskUserQuestion|app-contract|knowledge-capture|\brtk\b|Raw Import", "하네스 전용 도구 · 문서"),
    (r"[\uac00-\ud7a3]", "한글"),
    (r"/home/[a-z]|/mnt/c/|C:\\Users\\", "내 컴퓨터 경로"),
]


def files(root):
    for r, dirs, fs in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in {".git", "__pycache__", "node_modules"})
        for f in sorted(fs):
            if f == ".DS_Store":
                continue
            yield os.path.join(r, f)


def scan(root):
    hits = 0
    skills = []
    for p in files(root):
        rel = os.path.relpath(p, root)
        ext = os.path.splitext(p)[1].lower()
        if ext in BLOCKED_EXT:
            print(f"[파일 종류] {rel} — 실행 파일은 올릴 수 없다")
            hits += 1
            continue
        if ext not in TEXT_EXT:
            continue
        try:
            text = open(p, encoding="utf-8").read()
        except UnicodeDecodeError:
            print(f"[인코딩] {rel} — UTF-8 이 아니다")
            hits += 1
            continue
        if os.path.basename(p) == "SKILL.md":
            skills.append(rel)
            m = re.match(r"---\n(.*?)\n---\n", text, re.S)
            if not m:
                print(f"[구조] {rel} — 앞머리가 없다")
                hits += 1
            else:
                for key in ("name", "description"):
                    if not re.search(rf"^{key}:\s*\S", m.group(1), re.M):
                        print(f"[구조] {rel} — 앞머리에 {key} 가 없다")
                        hits += 1
        for i, line in enumerate(text.splitlines(), 1):
            for pat, why in RISKY + LEFTOVER:
                if re.search(pat, line, re.I):
                    print(f"[{why}] {rel}:{i} — {line.strip()[:110]}")
                    hits += 1
    if not skills:
        print("[구조] SKILL.md 가 하나도 없다")
        hits += 1
    elif len(skills) > 1 and not os.path.exists(os.path.join(root, "README.md")):
        print("[구조] 묶음인데 맨 위 README.md 가 없다 (제목이 묶음 이름이 된다)")
        hits += 1
    kind = "묶음" if len(skills) > 1 else "스킬 하나"
    print(f"scan: {kind} (SKILL.md {len(skills)}개), 걸린 곳 {hits}건")
    return hits


def make_zip(root, out):
    if scan(root):
        print("zip: scan 에 걸린 것이 있어 만들지 않았다")
        return 1
    root = os.path.abspath(root)
    top = os.path.basename(root.rstrip(os.sep))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    n = 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files(root):
            z.write(p, os.path.join(top, os.path.relpath(p, root)))
            n += 1
    print(f"zip: {out} — 파일 {n}개, {os.path.getsize(out):,} bytes")
    return 0


def first_block(section):
    m = re.search(r"`{3,4}[a-z]*\n(.*?)\n`{3,4}", section, re.S)
    return m.group(1).strip() if m else ""


def check(path):
    t = open(path, encoding="utf-8").read()
    parts = re.split(r"^## (\d+)\. ", t, flags=re.M)
    sec = {parts[i]: parts[i + 1] for i in range(1, len(parts) - 1, 2)}
    bad = 0

    def rule(num, label, limit=None, one_line=False, minimum=None):
        nonlocal bad
        s = first_block(sec.get(num, ""))
        if not s or "<" in s[:1]:
            print(f"[빈 칸] {num}. {label}")
            bad += 1
            return
        note = []
        if limit and len(s) > limit:
            note.append(f"{len(s)}자 > {limit}자")
        if one_line and "\n" in s:
            note.append("한 줄이 아니다")
        if minimum and len(s) < minimum:
            note.append(f"{len(s)}자 < 권장 {minimum}자")
        if note:
            bad += 1
        print(f"{'[길이] ' if note else '       '}{num}. {label}: {len(s)}자 {' · '.join(note)}")

    rule("3", "Name", limit=60, one_line=True)
    rule("4", "Summary", limit=300, one_line=True)
    rule("5", "Description", minimum=600)
    six = sec.get("6", "")
    blocks = re.findall(r"`{4}\n(.*?)\n`{4}", six, re.S)
    if len(blocks) < 2:
        print("[빈 칸] 6. See it in action — The request / The result 상자 두 개가 있어야 한다")
        bad += 1
    else:
        res = blocks[1]
        print(f"       6. The result: {len(res)}자" + ("" if len(res) >= 700 else " (700자 이상이 좋다)"))
        rl = res.splitlines()
        for i, line in enumerate(rl):
            starts = line.strip().startswith("|") and (i == 0 or not rl[i - 1].strip().startswith("|"))
            if starts and not (i + 1 < len(rl) and re.match(r"^\|[\s:|-]+\|$", rl[i + 1].strip())):
                print("[표] 6. The result — 표에 구분 줄 |---|---| 이 없다 (표로 그려지지 않는다)")
                bad += 1
                break
    note = re.search(r"\*\*Note for buyers.*?\n\n`{3}\n(.*?)\n`{3}", sec.get("11", ""), re.S)
    if note and len(note.group(1)) > 300:
        print(f"[길이] 11. Note for buyers: {len(note.group(1))}자 > 300자")
        bad += 1
    if re.search(r"gumroad|patreon|lemonsqueezy|buy\.stripe", t, re.I):
        print("[약관] 다른 곳의 결제 · 유료판 링크가 있다")
        bad += 1
    print(f"check: 고칠 곳 {bad}건")
    return 1 if bad else 0


def card(src, out, title, accent="#F2A93B"):
    from PIL import Image, ImageDraw, ImageFont

    def font(names, size):
        for n in names:
            for d in ("/usr/share/fonts/truetype/dejavu/", "/Library/Fonts/", "C:/Windows/Fonts/", ""):
                try:
                    return ImageFont.truetype(d + n, size)
                except OSError:
                    pass
        return ImageFont.load_default()

    mono = font(["DejaVuSansMono.ttf", "consola.ttf", "Menlo.ttc"], 24)
    monob = font(["DejaVuSansMono-Bold.ttf", "consolab.ttf", "Menlo.ttc"], 24)
    bold = font(["DejaVuSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf"], 28)
    lines = []
    for l in open(src, encoding="utf-8").read().strip("\n").splitlines():
        if not l.strip():
            lines.append(("", False))
            continue
        head = l.startswith("# ")
        if head:
            l = l[2:]
        ind = len(l) - len(l.lstrip())
        wrapped = [l] if l.lstrip().startswith("|") else textwrap.wrap(l, 98, subsequent_indent=" " * (ind + 2))
        lines += [(w, head) for w in wrapped]
    W, lh = 1600, 34
    H = 120 + lh * len(lines) + 50
    im = Image.new("RGB", (W, H), "#0F1720")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 76], fill="#1B2733")
    d.rectangle([0, 76, W, 80], fill=accent)
    d.text((40, 22), title, font=bold, fill="#F3EEE3")
    y = 110
    for l, head in lines:
        d.text((40, y), l, font=monob if head else mono, fill=accent if head else "#D7DEE6")
        y += lh
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    im.save(out)
    print(f"card: {out} — {W}x{H}, {len(lines)}줄 (표가 있으면 열어서 정렬을 본다)")
    return 0


def main(a):
    if len(a) >= 2 and a[0] == "scan":
        return 1 if scan(a[1]) else 0
    if len(a) >= 3 and a[0] == "zip":
        return make_zip(a[1], a[2])
    if len(a) >= 2 and a[0] == "check":
        return check(a[1])
    if len(a) >= 4 and a[0] == "card":
        return card(a[1], a[2], a[3], *(a[4:5]))
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
