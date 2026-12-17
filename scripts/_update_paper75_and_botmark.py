# -*- coding: utf-8 -*-
"""Dashboard update for paper-75 (15M-OA-2026) + 'made by 学术狐狸' marking."""
import json, re, os

ROOT = r"C:\Users\Administrator\wenallpapersstatus"
T_TITLE = "面向老年人的15分钟城市：健康与适老城市化的操作框架"
BOT = "学术狐狸"
BOT_TITLES = [
    "面向老年人的15分钟城市：健康与适老城市化的操作框架",
    "马来西亚城市社区适老化改造加权指标框架：系统综述、两轮结构化评分与层次分析",
    "马来西亚监狱老年服刑人员住区适老化环境评估：指标工具与 AHP 优先结构",
    "世界模型介导的住宅室内适老化评估：五十指标框架与可观测性轴",
    "中国监狱老年服刑人员居住环境适老化评估：指标框架与 AHP 权重体系",
]

# 1) status_data.json
p = os.path.join(ROOT, "status_data.json")
rows = json.load(open(p, encoding="utf-8"))
new_track = ("Scientific Reports (Rejected: 18f592ab-282a-47fb-91c9-3bd372a0da53) → "
             "Cities (Elsevier; in preparation, rebuilt manuscript 2026-12-17, not yet submitted)")
new_sit = ("待投稿（2026-12-17 本 bot「学术狐狸」按 indicator-pipeline 从零重做，S1–S6 全部完成："
           "1,686→962→561→278→7,011 行→5,727 概念→61 候选→17 条 5 维，125/125 AHP 矩阵 CR≤0.10；"
           "manuscript 30 页、4 图、10 项附件；目标期刊 Cities（Elsevier），尚未投稿）。"
           "旧 paper-12 的 Scientific Reports 拒稿历史保留在 Journal Track。"
           "论文仓库：https://github.com/WENQUAN0816/paper-75-Operationalising-15-Minute-City-Older-Adults-Indicator-Framework")
for r in rows:
    if r.get("title") in BOT_TITLES:
        r["madeBy"] = BOT
    if r.get("title") == T_TITLE:
        r["journalTrack"] = new_track
        r["updatedAt"] = "2026-12-17"
        r["situation"] = new_sit
        r["submissionSystemInfo"] = (
            "尚未投稿。2026-12-17 完成 S6 写稿（学术狐狸 indicator-pipeline 全流程重做）；"
            "目标期刊 Cities（Elsevier）；manuscript 30 页；未存储密码。"
            "论文仓库：https://github.com/WENQUAN0816/paper-75-Operationalising-15-Minute-City-Older-Adults-Indicator-Framework")
json.dump(rows, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("status_data rows:", len(rows), "| marked:", sum(1 for r in rows if r.get("madeBy") == BOT))

# 2) row_overrides.json
p2 = os.path.join(ROOT, "row_overrides.json")
ov = json.load(open(p2, encoding="utf-8"))
for t in BOT_TITLES:
    d = ov.setdefault(t, {})
    d["madeBy"] = BOT
ov.setdefault(T_TITLE, {}).update({
    "journalTrack": new_track,
    "updatedAt": "2026-12-17",
    "currentJournal": "Cities",
    "madeBy": BOT,
    "submissionSystemInfo": (
        "尚未投稿。2026-12-17 完成 S6 写稿（学术狐狸 indicator-pipeline 全流程重做）；"
        "目标期刊 Cities（Elsevier）；manuscript 30 页；未存储密码。"
        "论文仓库：https://github.com/WENQUAN0816/paper-75-Operationalising-15-Minute-City-Older-Adults-Indicator-Framework"),
})
json.dump(ov, open(p2, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("row_overrides updated")

# 3) situation_overrides.json
p3 = os.path.join(ROOT, "situation_overrides.json")
so = json.load(open(p3, encoding="utf-8"))
so[T_TITLE] = new_sit
json.dump(so, open(p3, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("situation_overrides updated")

# 4) build script: carry madeBy through parse_rows / enrich_rows and add a column
p4 = os.path.join(ROOT, "scripts", "build_status_page.py")
s = open(p4, encoding="utf-8").read()
if '"madeBy"' not in s:
    s = s.replace('''                    "title": row.get("title", ""),
                    "qualityRisk": row.get("qualityRisk", ""),''',
                  '''                    "title": row.get("title", ""),
                    "madeBy": row.get("madeBy", ""),
                    "qualityRisk": row.get("qualityRisk", ""),''', 1)
    s = s.replace('''        row["codexCode"] = row_override.get("codexCode", row.get("codexCode", ""))''',
                  '''        row["codexCode"] = row_override.get("codexCode", row.get("codexCode", ""))
        row["madeBy"] = row_override.get("madeBy", row.get("madeBy", ""))''', 1)
    s = s.replace('''      ["title", "论文标题"],''',
                  '''      ["title", "论文标题"],
      ["madeBy", "制作"],''', 1)
    open(p4, "w", encoding="utf-8").write(s)
    print("build script patched")
else:
    print("build script already has madeBy")
