# 数据源和备用入口

## 音乐

- **抖音双榜。** 星愿通常在北京时间 09:40、21:40 更新。官网失败时查同源镜像。 [热歌](https://xingyuan.beer/board/douyin/douyin-music-hot) · [飙升](https://xingyuan.beer/board/douyin/douyin-music-rise) · [采集说明](https://xingyuan.beer/data) · [镜像](https://github.com/gezhongjian/xingyuan-charts-data)
- **辅助榜。** 汽水通过星愿快照读取。QQ 走官网榜号 60 的公开前段，27 是新歌榜。网易云三榜各取前 100。 [汽水热歌](https://xingyuan.beer/board/qishui/qishui-hot) · [汽水新歌](https://xingyuan.beer/board/qishui/qishui-new) · [QQ 抖音热歌](https://y.qq.com/n/ryqq_v2/toplist/60) · 网易云[热歌](https://music.163.com/discover/toplist?id=3778678)／[新歌](https://music.163.com/discover/toplist?id=3779629)／[飙升](https://music.163.com/discover/toplist?id=19723756)
- **找试听。** 优先汽水，再查 QQ、网易云等平台。抖音原声页打不开时保留榜单链接。GD 仅作个人备用，接口曾拒绝访问。Embeat 用于找相似配乐。 [GD 站方指南](https://www.bilibili.com/opus/998560809508405289) · [Embeat](https://github.com/gdstudio-org/Embeat/blob/main/README_zh.md)

## 热梗和话题

- 梗 Book 订阅打不开时抽查首页。《断网补全计划》从作者合集取盘点。 [梗 Book 订阅](https://www.gengbook.com/feed.php) · [梗 Book 首页](https://www.gengbook.com/) · [断网补全计划](https://space.bilibili.com/646732586/lists/1737772?type=season)
- 找当下玩法用抖音热榜与挑战榜，查最早何时上榜看归档，查梗解释看词典。 [抖音热点榜](https://www.iesdouyin.com/share/billboard/) · [抖音挑战榜](https://xingyuan.beer/board/douyin/douyin-challenge) · [公开归档](https://github.com/solarhell/hot-search-crawler) · [中文梗 Wiki](https://cnmeme.wiki/developers/api/reference)

## 视频

- 从抖音原声页、歌名加「弹唱／清唱／指弹／合奏」和已核创作者找视频。低粉榜可补找候选。 [抖音低粉榜](https://okdata.online/zh/tools/hot-search/douyin/videos-low-fan/)
- 小红书按题材查原帖。飞瓜 B 站音乐日榜可补新作品与单日新增播放。 [飞瓜 B 站](https://bz.feigua.cn/)

## 音乐选题补充来源

- **B 站全站音乐榜**。日常读取官网热歌与二创两张榜，按各自最近已发布的榜期取数。二创榜附带的关联视频是选题线索，核对发布时间和作品本身后再判断是否值得跟。[全站音乐榜](https://www.bilibili.com/v/popular/music)
- **识曲与华语发行**。Shazam 中国区官方 CSV 提供近七天识曲排名；腾讯音乐由你榜取官方网页展示的本周动态前十，含平台更新时间。后者与 QQ 音乐部分数据重叠。[Shazam 中国榜](https://www.shazam.com/charts/top-200/china) · [由你榜和收录规则](https://www.tencentmusic.com/zh-cn/uni-chart.html)
- **首唱、访谈与发行**。吹音乐 RSS 取近七天最多八条线索；根据候选艺人补看本人账号、厂牌官号或首唱直播原帖，记录具体内容和日期。[吹音乐](https://blow.streetvoice.com/)
- **抖音与小红书**。按歌点原声或搜同款，记录版本、不同作者的近期作品和具体片段。小红书用歌名加“降调、和弦、副歌”等搜索笔记，引用观众需求时回到原帖。飞瓜账号可补看原声新增使用人数。[飞瓜指标](https://dy.feigua.cn/help/detail/23/7.html)
- **按内容方向补查**。合拍、下沉市场翻唱可查快手每日新增作品；卡点和转场查剪映模板用的音乐片段。海外选题查 Shorts 地区榜的创作量、Spotify Viral 的传播排名，再查中文平台原作。[飞瓜快手](https://ks.feigua.cn/help/detail/1101/9.html) · [剪映](https://www.jianying.com/web) · [Shorts 排名规则](https://support.google.com/youtube/answer/9014376) · [Spotify 榜单口径](https://support.spotify.com/us/artists/article/understanding-spotify-charts/)
