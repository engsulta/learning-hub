# Learning hub

Everything I learn, one illustrated page per lesson, on one site: **https://engsulta.github.io/learning-hub/**

## Add a lesson

Open Claude Code in this folder and say what you learned:

```text
/create-learning-html https://developer.apple.com/videos/play/wwdc2021/10133/
/create-learning-html today I learned how git rebase --onto works
```

Claude reads the source, writes and draws the lesson, and shows it to you. Push to `main` and it appears on the site.

Or put any HTML file in any folder and push. No list to update.

## Structure

```text
index.html                       the hub: folder tree, search, viewer (generated)
swift-ios/  ai/  git/  …         topics are folders, nested as deep as you like
  <lesson>/lesson.md             what you edit
  <lesson>/index.html            generated page, works offline
  anything.html                  hand-made pages are listed too
topics.json                      optional folder titles and their order
.claude/skills/create-learning-html/
                                 the skill, renderer and page templates
.github/workflows/pages.yml      rebuilds and publishes on every push
```

Git does not store empty folders, so an empty one holds a `.gitkeep` file.

## Preview

```sh
python3 .claude/skills/create-learning-html/scripts/learn.py build
open index.html
```

Needs Python 3.9 or newer. YouTube transcripts also need [yt-dlp](https://github.com/yt-dlp/yt-dlp).
