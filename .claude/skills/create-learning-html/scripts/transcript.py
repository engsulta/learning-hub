#!/usr/bin/env python3
"""Print a timestamped transcript for a YouTube or Apple Developer (WWDC) video.

  transcript.py URL > .sources/name.txt

YouTube needs yt-dlp. Transcripts are study input: keep them in .sources/ (git-ignored), never publish them.
"""
import html
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path
from urllib.parse import urlparse


def stamp(seconds):
    seconds = int(float(seconds))
    h, m, s = seconds // 3600, seconds // 60 % 60, seconds % 60
    return f'{h}:{m:02}:{s:02}' if h else f'{m}:{s:02}'


def apple(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    page = urllib.request.urlopen(request, timeout=30).read().decode('utf-8', 'replace')
    title = html.unescape(re.search(r'<title>(.*?)</title>', page, re.S)[1]).strip()
    cues = [(float(t), html.unescape(re.sub(r'<[^>]+>', '', text)).strip())
            for t, text in re.findall(r'<span data-start="([\d.]+)">(.*?)</span>', page, re.S)]
    return title, cues


def youtube(url):
    with tempfile.TemporaryDirectory() as tmp:
        run = subprocess.run(['yt-dlp', '--no-playlist', '--skip-download', '--write-subs', '--write-auto-subs', '--sub-langs', 'en,en-orig,en-US,en-GB',
                              '--sub-format', 'vtt', '--print', '%(title)s · %(channel)s', '--no-simulate',
                              '-o', f'{tmp}/v.%(ext)s', '--', url], capture_output=True, text=True)
        files = sorted(Path(tmp).glob('*.vtt'), key=lambda p: len(p.name))
        if not files:
            sys.exit('No English captions found.\n' + run.stderr.strip()[-600:])
        text = files[0].read_text(encoding='utf-8')
    cues, last = [], ''
    for block in re.split(r'\n\n+', text):
        m = re.search(r'(?:(\d+):)?(\d+):(\d+)\.\d+ -->[^\n]*\n(.*)', block, re.S)
        if not m:
            continue
        start = int(m[1] or 0) * 3600 + int(m[2]) * 60 + int(m[3])
        # Automatic captions roll: each cue repeats the previous line.
        for line in m[4].splitlines():
            line = html.unescape(re.sub(r'<[^>]+>', '', line)).strip()
            if line and line != last:
                cues.append((start, line))
                last = line
    return run.stdout.strip(), cues


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    url = sys.argv[1]
    host = (urlparse(url).hostname or '').removeprefix('www.').removeprefix('m.')
    if urlparse(url).scheme != 'https' or host not in ('developer.apple.com', 'youtube.com', 'youtu.be'):
        sys.exit('Pass an https YouTube or developer.apple.com video URL')
    title, cues = apple(url) if host == 'developer.apple.com' else youtube(url)
    if not cues:
        sys.exit('This page has no transcript')
    print(f'{title}\n{url}\n')
    start, row = cues[0][0], []
    for t, text in cues + [(float('inf'), '')]:
        if row and t - start >= 30:
            print(f'[{stamp(start)}] {" ".join(row)}')
            start, row = t, []
        if text:
            row.append(text)


if __name__ == '__main__':
    main()
