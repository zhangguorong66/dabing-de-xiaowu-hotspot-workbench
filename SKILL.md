---
name: dabing-de-xiaowu-hotspot-workbench
display_name: "大冰的小屋 · 热点监控工作台"
display_name_en: "大冰的小屋 · Hotspot Workbench"
description: "核查热门音乐、热梗、可复拍视频和 AI 创作资讯，生成可打开的 HTML 热点日报。适用于音乐博主找歌、找选题、更新工作台。"
description_zh: "为音乐创作者生成带证据链接的热点日报，覆盖热歌、热梗、可复拍视频和 AI 创作资讯。"
description_en: "Build a sourced HTML hotspot report for music creators, covering songs, memes, video formats, and AI production news."
examples_zh:
  - "更新今天的音乐热点日报，找三条值得拍的选题。"
  - "用现有日报归档重建热点监控工作台。"
examples_en:
  - "Refresh today's music hotspot report and find three ideas to film."
  - "Rebuild the hotspot workbench from the existing reports."
version: "1.0.0"
author: "大冰的小屋"
---

# 大冰的小屋 · 热点监控工作台

把公开音乐榜、近期热梗、可复拍作品和创作工具动态做成一份能直接打开的本地网页。用用户指定项目目录保存工作台和日期归档。没有指定时，在当前工作区新建「音乐热点」。脚本与模板路径从本技能目录解析。需要 Python 3.9 或更高版本，采集时需要联网。

1. 在同一项目目录使用独立的新临时文件。运行 `python3 scripts/hotspots.py collect --music-support --bilibili-candidates --output <取数.json>`，再运行 `python3 scripts/prepare.py --input <取数.json> --output <草稿.json>`。查看 @references/sources.md 里的公开补查入口。
2. 出处、发布时间或榜期与采集时间分开记录。抖音、汽水、QQ、网易云、B 站、Shazam 和腾讯音乐由你榜用于选歌。按同一歌手和版本比较榜位，榜单镜像只计一次。只有可比记录才能写涨跌，只有实播成功才能标记已实播。给至多三条值得拍的作品写清依据和拍法。
3. 查抖音话题与挑战榜，回到代表原帖核对热度。找可复拍视频时从抖音原声和近期相关作品开始，再补小红书和 B 站。视频的赞、评、藏、转取自同次原帖读数。缺数保留为观察线索。AI 资讯从 AIHOT 发现，按音乐、封面或视频创作筛选，并回官方原文核验。
4. 按 @references/workbench.md 补齐日报字段。已有同日归档时保留更完整的核验数据及原时间。运行 `python3 scripts/workbench.py validate --input <日报.json>`，再运行 `python3 scripts/workbench.py publish --workspace <项目目录> --input <日报.json>`。检查生成的「热点监控工作台.html」能显示本期各栏，交付文件链接。已有日报时可以用 `rebuild --workspace <项目目录>` 重新生成网页。
