# -*- coding: utf-8 -*-
import re
p = r"C:\Users\Administrator\wenallpapersstatus\README.md"
s = open(p, encoding="utf-8").read()
old_track = "Scientific Reports (Rejected: 18f592ab-282a-47fb-91c9-3bd372a0da53)"
new_track = "Scientific Reports (Rejected: 18f592ab-282a-47fb-91c9-3bd372a0da53) → Cities (Elsevier; in preparation, rebuilt manuscript 2026-12-17, not yet submitted)"
if old_track in s and "in preparation, rebuilt manuscript" not in s:
    s = s.replace(old_track, new_track)
# update the submission system cell text for that row
old_cell_start = "Springer Nature / Scientific Reports；Submission ID：18f592ab-282a-47fb-91c9-3bd372a0da53"
new_cell_start = ("尚未投稿（2026-12-17 学术狐狸按 indicator-pipeline 从零重做，S1–S6 完成，manuscript 30 页）；"
                  "目标期刊 Cities（Elsevier）。旧记录：Springer Nature / Scientific Reports；Submission ID：18f592ab-282a-47fb-91c9-3bd372a0da53")
if old_cell_start in s and "尚未投稿（2026-12-17 学术狐狸" not in s:
    s = s.replace(old_cell_start, new_cell_start, 1)
# add a bot note after the first "> **按状态显示/隐藏**" block if not present
if "本 bot（学术狐狸）制作" not in s:
    marker = "## 颜色图例"
    note = ("**本 bot（学术狐狸 / agefriendly）制作的论文（5 篇，index.html 表「制作」列标注）：**\n"
            "《面向老年人的15分钟城市：健康与适老城市化的操作框架》· 《马来西亚城市社区适老化改造加权指标框架》· "
            "《马来西亚监狱老年服刑人员住区适老化环境评估》· 《世界模型介导的住宅室内适老化评估》· "
            "《中国监狱老年服刑人员居住环境适老化评估》。\n\n")
    if marker in s:
        s = s.replace(marker, note + marker, 1)
open(p, "w", encoding="utf-8").write(s)
print("README updated:", "in preparation, rebuilt manuscript" in s, "| note:", "本 bot（学术狐狸）制作" in s)
