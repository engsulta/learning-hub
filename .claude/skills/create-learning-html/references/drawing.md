# Drawing to explain

Pick the picture from the question it answers. One question per picture.

| The reader asks | Use |
| --- | --- |
| What happens, in what order? | `flow` |
| What repeats? | `cycle` |
| What sits on top of what? | `layers` |
| Who talks to whom, and when? | `sequence` |
| How are these different? | `compare` |
| Which one do I choose? | `decision` |
| What contains what? | `tree` |
| What changed over time? | `timeline` |
| Which one fits *my* requirements? | `advisor` |
| What changes if I move this part? | `placement` |
| What does it look like? What moves or changes state? | `drawing` |

Every block starts with `Title | takeaway`. The takeaway is a full sentence saying what to notice, not a repeat of the title. Start a name with `* ` to highlight it; highlight one thing.

````text
```flow
From tap to pixel | Only the last step touches the main thread.
Tap | The user asks for data
* Fetch | Runs in the background
Render | Back on the main thread
```
```cycle
The agent loop | It stops when the model asks for no more tools.
Read the goal
* Choose a tool
Run it
Look at the result
```
```sequence
A cached request | The second request never reaches the database.
App | Cache | get user 7
Cache | App | < found
```
```compare
Two ways to undo | Choose by whether others already have the commit.
* revert | Adds a new commit | Safe on shared branches
reset | Moves the branch back | Rewrites history
```
```decision
Struct or class | Start with a struct.
Do two places need to share one value?
No | Struct
Yes | Class or actor
```
```tree
A lesson folder | Two spaces per level, one root.
topics | one folder per topic
  git
    * rebase | one folder per lesson
```
````

`layers` (top first) and `timeline` (`when | what`) use the same `name | text` lines as `flow`. `<` before a sequence message makes it a dashed reply.

## Interactive blocks

Use these when the answer depends on the reader. One or two per lesson.

````text
```advisor
Where should this run? | Requirements choose the place, not taste.
place On the phone | Swift code and Apple's model.
place My server | One backend for every platform.
need Works offline | + The model is on the device. | - It needs a network.
need Same on Android | - Swift stays on Apple devices. | + One API for all.
none | Split it: offline part on the phone, shared part on the server.
```
```placement
Where each part runs | Every part can move on its own.
places Phone | My server
part Screen | * Phone: Always here.
part Model | * Phone: Free and offline. | My server: Any model, but it needs a network.
all Phone | Works offline.
mixed | If one place is down, the agent stops.
```
````

`advisor`: list places simplest first, because the earlier one wins a tie. Each `need` has one reason per place, in order: `+` helps, `~` works with a catch, `-` rules it out. `placement`: `*` marks where a part starts, and leaving out a place means the part cannot run there.

## Free drawing

Use `drawing` when the idea has a shape: memory, queues, trees, network layouts, state that moves. Write SVG with classes only. Colours come from the theme, so it works in light and dark.

````text
```drawing
An actor lets one task in at a time | Waiting is what protects the value.
step | Two tasks want to change the same counter.
step | Task A enters. Task B waits at the door.
<svg viewBox="0 0 720 220">
  <rect class="box accent" x="420" y="50" width="220" height="120" rx="14"/>
  <text class="strong" x="530" y="116">counter</text>
  <circle class="dot" cx="80" cy="70" r="14" data-only="1"/>
  <circle class="dot" cx="450" cy="80" r="14" data-step="2"/>
  <path class="line arrow" d="M110 70H410"/>
</svg>
```
````

- Elements: svg, g, rect, circle, ellipse, line, polyline, polygon, path, text, tspan, title.
- Shapes: `box` with `accent`, `warm`, `blue`, `ghost` or `solid`; `dot` with `warm` or `blue`.
- Lines: `line` with `arrow` or `both`, and `dashed`, `accent`, `warm` or `blue`.
- Text: `label`, `strong`, `sub`, `mono`, plus `start` or `end` alignment (centred by default). Text on a `solid` box also takes `solid`. SVG text does not wrap; use one `<text>` per line.
- Meaning of colour: `accent` is the thing being taught, `warm` is a problem, `blue` is a second actor. Everything else stays neutral.
- viewBox width 640–800 suits most drawings. Leave 20 units of space around boxes and 12 inside them.

**Steps** turn a drawing into a walkthrough. Add two or more `step | caption` lines. `data-step="2"` appears at step 2 and stays; `data-only="2"` shows during step 2 only. Everything unmarked is always visible. Use steps when something moves or changes, one change per step.

The renderer rejects labels that leave the canvas. It cannot see overlaps, so look at the result.
