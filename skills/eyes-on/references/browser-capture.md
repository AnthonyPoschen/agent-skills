# Browser capture

```sh
node ~/.agents/skills/eyes-on/scripts/see.mjs \
  --url 'http://127.0.0.1:PORT/path' \
  --out "$(mktemp -d)"
```

Use the installed [capture script](../scripts/see.mjs) if the skill lives
elsewhere. The script needs Playwright (set `EYES_ON_PLAYWRIGHT` to the
package root when it is absent from `NODE_PATH`) and Chromium on `PATH`
(`EYES_ON_CHROMIUM` overrides).

Defaults are a desktop viewport (`1280x800`) and a phone viewport
(`390x844`), in light and dark. Add `--wait` or `--scroll` with a CSS
selector so the shot contains the change and its neighbors. Add `--full`
only when the change is the page's vertical composition. A long image hides
the detail you need to judge.

Read `eyes.txt` in the output directory. It lists the PNGs. Look at each one.

## Interactive states

The script opens a fresh page for each capture. For a state that requires
input, save the before and after images from the same running session with
the browser tool. A fresh page at the same URL may lose that state.
Inspect every saved image before reporting the result.
