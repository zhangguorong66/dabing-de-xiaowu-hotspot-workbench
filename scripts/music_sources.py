"""Public music charts and first-hand editorial leads used by the daily report."""
import csv
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
import io
import json
import re
from urllib.parse import quote, urlsplit
import xml.etree.ElementTree as ET

BEIJING = timezone(timedelta(hours=8))
BILI = 'https://www.bilibili.com/v/popular/music'
SHAZAM = 'https://www.shazam.com/charts/top-200/china'
UNI = 'https://www.tencentmusic.com/zh-cn/uni-chart.html'
BLOW = 'https://blow.streetvoice.com/feed/'
EXTRA_BOARDS = {
    'bili_hot': ('B站全站热歌榜', BILI + '?list_type=1'),
    'bili_remix': ('B站全站二创榜', BILI + '?list_type=3'),
    'shazam_cn': ('Shazam 中国识曲榜（近7天）', SHAZAM),
    'tme_uni': ('腾讯音乐由你榜（本周动态前10）', UNI),
}

# These pages are review routes. Opening a route does not verify a trend.
REVIEW_ROUTES = [
    ('按需核查 · 抖音音乐新增使用人数（飞瓜账号）', 'https://dy.feigua.cn/'),
    ('按需核查 · 快手热门音乐与新增作品（飞瓜账号）', 'https://ks.feigua.cn/'),
    ('按需核查 · 剪映热门模板与卡点', 'https://www.jianying.com/web'),
    ('海外选曲 · YouTube Shorts 歌曲榜', 'https://artists.youtube.com/charts/'),
    ('海外选曲 · Spotify Viral（按地区选榜）', 'https://charts.spotify.com/charts/overview/global'),
]


def read_board(key, read, now):
    name, url = EXTRA_BOARDS[key]
    if key.startswith('bili_'):
        released, tracks = bilibili(read, now, 3 if key == 'bili_remix' else 1)
    elif key == 'shazam_cn':
        released, tracks = shazam(read)
    else:
        released, tracks = uni(read)
    return {'name': name, 'source': url, 'status': 'available', 'captured_at': now.isoformat(),
            'released_at': released, 'tracks': tracks}


def bilibili(read, now, list_type):
    def data(path):
        response = json.loads(read('https://api.bilibili.com/x/copyright-music-publicity/toplist/' + path,
                                   user_agent='Mozilla/5.0'))
        if response['code'] != 0:
            raise ValueError('B站未返回本期榜单')
        return response['data']['list']

    periods = data(f'all_period?list_type={list_type}')
    period = max((item for year in periods.values() for item in year
                  if 0 < item['publish_time'] <= now.timestamp()), key=lambda item: item['publish_time'])
    tracks = []
    for row in data(f"music_list?list_id={period['ID']}"):
        song = {'rank': row['rank'], 'title': row['music_title'], 'artists': [row['singer']],
                'url': 'https://music.bilibili.com/pc/music-detail?music_id=' + quote(str(row['music_id']))}
        works = [v for v in row.get('arc_list') or []
                 if v.get('title') and re.fullmatch(r'BV[0-9A-Za-z]{10}', v.get('bvid') or '')]
        if works:
            work = next((v for v in works if '翻唱' in (v.get('creation_tag') or '')), works[0])
            song['work'] = {'label': work['title'], 'url': f"https://www.bilibili.com/video/{work['bvid']}/"}
        tracks.append(song)
    return datetime.fromtimestamp(period['publish_time'], BEIJING).isoformat(), tracks


def shazam(read):
    raw = read('https://www.shazam.com/services/charts/csv/top-200/china', user_agent='Mozilla/5.0')
    stream = io.StringIO(raw.lstrip('\ufeff\r\n'))
    period = next(csv.reader(stream), [])
    if not period or 'past 7 days' not in period[0]:
        raise ValueError('Shazam 榜期或统计窗口无法确认')
    day = parsedate_to_datetime(period[0].split(' [')[0] + ' 00:00:00 GMT').date()
    songs = [{'rank': int(r['Rank']), 'title': r['Title'], 'artists': [r['Artist']]}
             for r in csv.DictReader(stream)]
    return day.isoformat(), songs


def uni(read):
    api = 'https://yobang.tencentmusic.com/unichartsapi/v1/songs/charts/dynamic?limit=10&platform=website&offset=0'
    d = json.loads(read(api, user_agent='Mozilla/5.0'))['data']
    songs = []
    for row in d['chartsList']:
        song = {'rank': row['rank'], 'title': row['songName'], 'artists': [row['singerName']]}
        if row.get('qyTrackMid'):
            song['url'] = 'https://y.qq.com/n/ryqq_v2/songDetail/' + quote(row['qyTrackMid'])
        songs.append(song)
    return datetime.strptime(d['updateTime'], '%Y.%m.%d %H:%M').replace(tzinfo=BEIJING).isoformat(), songs


def artist_news(read, now):
    root = ET.fromstring(read(BLOW, user_agent='Mozilla/5.0'))
    channel = root.find('channel')
    if channel is None:
        raise ValueError('无法识别吹音乐订阅')
    entries = []
    for item in channel.findall('item'):
        title, url = item.findtext('title') or '', item.findtext('link') or ''
        if urlsplit(url).hostname != 'blow.streetvoice.com' or not title:
            continue
        published = parsedate_to_datetime(item.findtext('pubDate'))
        if now - timedelta(days=7) <= published <= now:
            entries.append({'title': title, 'published_at': published.astimezone(BEIJING).isoformat(), 'url': url})
    return sorted(entries, key=lambda x: x['published_at'], reverse=True)[:8]
