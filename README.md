# 大冰的小屋 · 热点监控工作台

给音乐博主用的热点日报。首页标出优先选题和榜单速览，分栏查看音乐、话题、可复拍视频和 AI 创作资讯。

- [网页快照](index.html)可保存到本地并在浏览器打开。它包含一份标明日期的公开样例，联网采集需运行下方脚本。
- [Skill 使用说明](SKILL.md)说明如何取数、核验和发布。[下载 WorkBuddy ZIP](downloads/大冰的小屋-热点监控-WorkBuddy.zip?raw=true) 可本地导入。

## 生成自己的日报

需要 Python 3.9 或以上及网络访问。在仓库根目录执行：

```sh
python3 scripts/hotspots.py collect --music-support --bilibili-candidates --output collect.json
python3 scripts/prepare.py --input collect.json --output draft.json
```

按[日报说明](references/workbench.md)核验草稿中的选题及视频原帖，补齐话题和 AI 资讯，再执行：

```sh
python3 scripts/workbench.py publish --workspace ./音乐热点 --input draft.json
```

项目目录中的 HTML 可离线浏览，日期归档可用于日后重建。采集结果以来源公开可见的数据为准。
