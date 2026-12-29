# One page that hosts many pages
Summary: Let every page describe itself, then let a build step collect those descriptions into one hub. You only ever add pages; the hub follows.
Source: Hands-on: building this learning hub
Kind: practice
Learned: 2026-12-29
Level: Beginner
Tags: github pages, github actions, static site, html

## The big idea
You have many HTML pages and want one front door that always lists them all. Writing that list by hand works for three pages. By the thirtieth, you forget one.

Think of a library. Each book has a label on its spine. Nobody types the catalogue from memory: someone walks along the shelves and reads the labels. Here the label is a few `<meta>` tags, and the walk is a small script.

```drawing
The hub is collected, not written | A page joins the hub because it carries a label. No list is edited.
step | Two lesson pages sit in folders. Each has a small label with its title, topic and date.
step | A script walks the folders and reads only the labels.
step | It writes the labels into one hub page as cards.
step | A new lesson arrives. The next walk finds it, and the hub gains a card.
<svg viewBox="0 0 760 330">
  <rect class="box" x="40" y="30" width="150" height="70" rx="10"/><text x="115" y="60">Actors</text><rect class="box accent" x="70" y="72" width="90" height="18" rx="5"/><text class="sub" x="115" y="86">label</text>
  <rect class="box" x="40" y="120" width="150" height="70" rx="10"/><text x="115" y="150">Rebase</text><rect class="box accent" x="70" y="162" width="90" height="18" rx="5"/><text class="sub" x="115" y="176">label</text>
  <g data-step="4"><rect class="box warm" x="40" y="210" width="150" height="70" rx="10"/><text x="115" y="240">Queues (new)</text><rect class="box accent" x="70" y="252" width="90" height="18" rx="5"/><text class="sub" x="115" y="266">label</text></g>
  <g data-step="2"><path class="line accent arrow" d="M196 65C250 65 250 140 298 148"/><path class="line accent arrow" d="M196 155H298"/>
  <rect class="box blue" x="304" y="120" width="140" height="70" rx="35"/><text class="strong" x="374" y="152">script</text><text class="sub" x="374" y="172">reads labels</text></g>
  <path class="line warm arrow" d="M196 245C250 245 250 172 298 163" data-step="4"/>
  <g data-step="3"><path class="line accent arrow" d="M450 155H512"/><rect class="box" x="520" y="30" width="200" height="250" rx="14"/><text class="strong" x="620" y="60">Hub</text>
  <rect class="box accent" x="540" y="78" width="160" height="46" rx="8"/><text x="620" y="106">Actors</text>
  <rect class="box accent" x="540" y="136" width="160" height="46" rx="8"/><text x="620" y="164">Rebase</text></g>
  <g data-step="4"><rect class="box warm" x="540" y="194" width="160" height="46" rx="8"/><text x="620" y="222">Queues</text></g>
  <text class="sub" x="115" y="308">lesson folders</text><text class="sub" x="620" y="308">what visitors open</text>
</svg>
```

## How it works
### From a push to a live site
GitHub Pages serves plain files: no server code and no database. So all the thinking must happen *before* the files are uploaded. GitHub Actions is the computer that does it.

```sequence
What one push starts | The browser only meets finished files. All the work happened during the build.
You | GitHub | push to main
GitHub | Actions | start the workflow
Actions | Build folder | render pages, build the hub
Build folder | Pages | upload the folder
Browser | Pages | open the hub
Pages | Browser | < plain HTML files
```

### The label
Each lesson starts with tags the visitor never sees. The hub reads these and ignores the rest of the page.

```html git/rebase/index.html
<meta name="learning-title" content="Rebase, drawn">
<meta name="learning-learned" content="2026-12-29">
<meta name="learning-tags" content="git, history">
```

### Showing a page inside the hub
Clicking a card changes the address to `#/git/rebase`. The part after `#` never goes to the server, so the hub stays open. JavaScript reads it and loads that lesson in an `<iframe>`, a window onto another page.

```flow
Opening a lesson | The address holds the choice, so Back, bookmarks and shared links work.
Click a card | The address becomes `#/git/rebase`
* hashchange | The browser tells the script
Look it up | Find the lesson with that id
iframe | Load only that page
```

### Embed the pages, or link to them?
There are two ways to put many pages behind one.

```compare
Where do the lessons live? | A collection that keeps growing should load pages one at a time.
Embedded in the hub | One file you can email | Every visit downloads every lesson | Ten reports with screenshots can pass 15 MB
* Loaded on demand | Hub stays small however many lessons exist | Each lesson has its own link | Needs the folder or a website beside it
```

This hub loads on demand.

## In practice
The core of the build fits on one screen: walk, read labels, write one file.

```python hub.py
import json, re
from pathlib import Path

lessons = []
for page in Path(".").glob("*/**/*.html"):
    label = re.search(r'name="learning-title" content="([^"]*)"', page.read_text())
    lessons.append({"title": label[1] if label else page.stem, "url": str(page)})

data = json.dumps(lessons).replace("<", "\\u003c")
template = Path("hub-template.html").read_text()
Path("index.html").write_text(template.replace("DATA", data))
```

The workflow then uploads the result. Three permissions matter: `contents: read` to see the files, and `pages: write` with `id-token: write` to publish them.

```yaml .github/workflows/pages.yml
steps:
  - uses: actions/checkout@v7
  - run: python3 hub.py
  - uses: actions/upload-pages-artifact@v5
    with:
      path: .
  - uses: actions/deploy-pages@v5
```

## Watch out
- **Set the Pages source to GitHub Actions** in the repository settings. Otherwise the workflow has nowhere to deploy.
- **A project site lives in a subfolder**, such as `/learning-hub/`. A link starting with `/` skips that folder and breaks. Use relative links.
- **Escape `<` in embedded data.** A title containing `</script>` would end the script early and break the page. That is what the `.replace` above prevents.
- **A Pages site is public** on a free account. Do not publish work notes or secrets.

> If a push does not show up, open the Actions tab first. A failed build leaves the old site online, so nothing looks broken.

## Check yourself
```quiz
You add a lesson folder and push. Which list do you edit? | None. The build scans the folders and reads the new page's label.
Why can't the hub simply list the folders when a visitor opens it? | Pages only serves files. It has no code that can look inside a folder, so the list must be made during the build.
Why does the address use `#/git/rebase` instead of `/git/rebase`? | The part after `#` stays in the browser. Without it, the server would look for a real file at that path and return 404.
A link to `/git/a.html` works on your machine but fails on the site. Why? | The site lives under `/learning-hub/`. The leading slash points to the root of the domain, outside it.
```

## Keep this
| Piece | Job |
| --- | --- |
| `<meta>` label | Lets a page describe itself |
| Build script | Collects labels and writes the hub |
| GitHub Actions | Runs the script on every push |
| GitHub Pages | Serves the finished files |
| `#/topic/lesson` | Remembers which lesson is open |

Next: read [how Pages publishes from a workflow](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site), then try adding a check that fails the build when a link is broken.
