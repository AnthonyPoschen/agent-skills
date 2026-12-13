#!/usr/bin/env node
// Layout verdict for the eyes-on skill: catches the defects a reviewer most
// often finds by eye (sideways scroll, clipped text, overlapping or
// off-screen controls) before anyone spends a screenshot round on them.
// Prints one line per viewport and one verdict line. Exit codes:
// 0 PASS, 1 FAIL, 2 UNSURE (page did not load or wait timed out), 3 check error.

import { createRequire } from "node:module"
import { spawnSync } from "node:child_process"
import { existsSync, mkdirSync, writeFileSync } from "node:fs"
import { join } from "node:path"

const args = process.argv.slice(2)

if (args.includes("--help") || args.includes("-h")) {
  process.stdout.write(`Usage: node layout-verdict.mjs --url URL --out DIR [options]

Options:
  --size WxH     Viewport. Repeat for more than one.
                 Default: 2560x1440 1440x900 390x844 320x640
  --wait CSS     Wait until this selector is visible
  --settle MS    Pause after load so fonts and layout settle. Default: 400
  --ignore CSS   Skip elements matching this selector (repeatable), such as
                 an intentional marquee or a carousel track

Checks per viewport:
  overflow-x  the page scrolls sideways
  clipped     text cut by its own box (overflow hidden/clip), not ellipsis
  overlap     two visible controls (a, button, input, select, textarea,
              [role=button], [role=link]) overlap and neither contains the other
  offscreen   a visible control sits partly outside the viewport width

Full findings go to DIR/layout.json. Read it only on FAIL or UNSURE.
Reads Playwright from NODE_PATH or EYES_ON_PLAYWRIGHT (package root).
Uses chromium on PATH, or EYES_ON_CHROMIUM.
`)
  process.exit(0)
}

function fail(message) {
  process.stderr.write(`layout-verdict.mjs: ${message}\n`)
  process.stdout.write(`ERROR ${message}\n`)
  process.exit(3)
}

function option(name) {
  const values = []
  for (let i = 0; i < args.length; i += 1) {
    if (args[i] === name) {
      const value = args[i + 1]
      if (value == null || value.startsWith("--")) {
        fail(`missing value for ${name}`)
      }
      values.push(value)
      i += 1
    }
  }
  return values
}

function parseSize(raw) {
  const match = /^(\d+)x(\d+)$/.exec(raw)
  if (match == null) {
    fail(`size must look like 1280x800, got ${raw}`)
  }
  return { width: Number(match[1]), height: Number(match[2]), label: raw }
}

function findPlaywrightRoot() {
  if (process.env.EYES_ON_PLAYWRIGHT) {
    return process.env.EYES_ON_PLAYWRIGHT
  }
  const starts = [process.cwd()]
  if (process.env.NODE_PATH) {
    starts.push(...process.env.NODE_PATH.split(":"))
  }
  if (process.env.HOME) {
    starts.push(join(process.env.HOME, ".local/share/mise/installs/npm-playwright/latest/node_modules"))
  }
  for (const start of starts) {
    let dir = start
    for (let depth = 0; depth < 6; depth += 1) {
      for (const candidate of [join(dir, "node_modules", "playwright"), join(dir, "playwright")]) {
        if (existsSync(join(candidate, "package.json"))) {
          return candidate
        }
      }
      const parent = join(dir, "..")
      if (parent === dir) {
        break
      }
      dir = parent
    }
  }
  return ""
}

function findChromium() {
  if (process.env.EYES_ON_CHROMIUM) {
    return process.env.EYES_ON_CHROMIUM
  }
  for (const name of ["chromium", "chromium-browser", "google-chrome", "google-chrome-stable"]) {
    const found = spawnSync("sh", ["-c", `command -v ${name}`], { encoding: "utf8" })
    if (found.status === 0 && found.stdout.trim() !== "") {
      return found.stdout.trim()
    }
  }
  return ""
}

// Runs inside the page. Keep it self-contained.
function inspect(ignore) {
  const skip = (el) => ignore.some((sel) => el.closest(sel) != null)
  const visible = (el, rect) => {
    if (rect.width < 2 || rect.height < 2) return false
    const style = getComputedStyle(el)
    return style.visibility !== "hidden" && style.display !== "none" && Number(style.opacity) > 0.01
  }
  const name = (el) => {
    let out = el.tagName.toLowerCase()
    if (el.id) return `${out}#${el.id}`
    const cls = [...el.classList].slice(0, 2).join(".")
    if (cls) out += `.${cls}`
    const text = (el.innerText || el.value || "").trim().replace(/\s+/g, " ").slice(0, 30)
    return text ? `${out} "${text}"` : out
  }
  const findings = []
  const vw = document.documentElement.clientWidth
  const sw = document.documentElement.scrollWidth
  if (sw > vw + 1) {
    findings.push({ check: "overflow-x", detail: `scrollWidth ${sw} > viewport ${vw}` })
  }
  for (const el of document.body.querySelectorAll("*")) {
    if (skip(el)) continue
    const style = getComputedStyle(el)
    const clipsX = ["hidden", "clip"].includes(style.overflowX)
    const clipsY = ["hidden", "clip"].includes(style.overflowY)
    if (!clipsX && !clipsY) continue
    const hasText = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim() !== "")
    if (!hasText) continue
    const rect = el.getBoundingClientRect()
    if (!visible(el, rect)) continue
    if (style.textOverflow === "ellipsis" || style.webkitLineClamp !== "none" && style.webkitLineClamp != null && style.webkitLineClamp !== "") continue
    const cutX = clipsX && el.scrollWidth > el.clientWidth + 1
    const cutY = clipsY && el.scrollHeight > el.clientHeight + 1
    if (cutX || cutY) {
      findings.push({ check: "clipped", el: name(el), detail: `scroll ${el.scrollWidth}x${el.scrollHeight} > box ${el.clientWidth}x${el.clientHeight}` })
    }
  }
  const controls = []
  for (const el of document.body.querySelectorAll("a[href], button, input:not([type=hidden]), select, textarea, [role=button], [role=link]")) {
    if (skip(el)) continue
    const rect = el.getBoundingClientRect()
    if (!visible(el, rect)) continue
    controls.push({ el, rect })
    if (rect.left < -1 || rect.right > vw + 1) {
      findings.push({ check: "offscreen", el: name(el), detail: `left ${Math.round(rect.left)} right ${Math.round(rect.right)} viewport ${vw}` })
    }
  }
  for (let i = 0; i < controls.length; i += 1) {
    for (let j = i + 1; j < controls.length; j += 1) {
      const a = controls[i]
      const b = controls[j]
      if (a.el.contains(b.el) || b.el.contains(a.el)) continue
      const w = Math.min(a.rect.right, b.rect.right) - Math.max(a.rect.left, b.rect.left)
      const h = Math.min(a.rect.bottom, b.rect.bottom) - Math.max(a.rect.top, b.rect.top)
      if (w > 2 && h > 2) {
        findings.push({ check: "overlap", el: `${name(a.el)} / ${name(b.el)}`, detail: `${Math.round(w)}x${Math.round(h)}px` })
      }
    }
  }
  return findings
}

const urlValues = option("--url")
const outValues = option("--out")
if (urlValues.length !== 1) fail("pass one --url")
if (outValues.length !== 1) fail("pass one --out")
const url = urlValues[0]
const outDir = outValues[0]
const sizeArgs = option("--size")
const sizes = (sizeArgs.length === 0 ? ["2560x1440", "1440x900", "390x844", "320x640"] : sizeArgs).map(parseSize)
const waitArgs = option("--wait")
const settleArgs = option("--settle")
if (waitArgs.length > 1 || settleArgs.length > 1) fail("pass --wait and --settle at most once")
const waitSelector = waitArgs[0] ?? ""
const settle = settleArgs.length === 0 ? 400 : Number(settleArgs[0])
if (!Number.isFinite(settle) || settle < 0) fail("--settle must be a number of milliseconds")
const ignore = option("--ignore")

const playwrightRoot = findPlaywrightRoot()
if (playwrightRoot === "") fail("Playwright was not found. Set EYES_ON_PLAYWRIGHT to the playwright package root.")
const require = createRequire(import.meta.url)
const { chromium } = require(join(playwrightRoot, "index.js"))
const executablePath = findChromium()
mkdirSync(outDir, { recursive: true })

const launchOptions = { headless: true }
if (executablePath !== "") launchOptions.executablePath = executablePath

let browser
try {
  browser = await chromium.launch(launchOptions)
} catch (error) {
  fail(`browser did not launch: ${String(error.message).split("\n")[0]}`)
}

const report = { url, viewports: [] }
let failed = false
let unsure = false
try {
  for (const size of sizes) {
    const context = await browser.newContext({ viewport: { width: size.width, height: size.height }, deviceScaleFactor: 1 })
    const page = await context.newPage()
    const entry = { size: size.label, status: "PASS", findings: [] }
    try {
      await page.goto(url, { waitUntil: "load", timeout: 20000 })
      if (waitSelector !== "") {
        await page.waitForSelector(waitSelector, { state: "visible", timeout: 20000 })
      }
      await new Promise((resolve) => setTimeout(resolve, settle))
      entry.findings = await page.evaluate(inspect, ignore)
      if (entry.findings.length > 0) {
        entry.status = "FAIL"
        failed = true
      }
    } catch (error) {
      entry.status = "UNSURE"
      entry.error = String(error.message).split("\n")[0]
      unsure = true
    } finally {
      await context.close()
    }
    report.viewports.push(entry)
    const counts = {}
    for (const f of entry.findings) counts[f.check] = (counts[f.check] ?? 0) + 1
    const summary = Object.entries(counts).map(([k, v]) => `${k}=${v}`).join(" ")
    process.stdout.write(`${entry.status} ${size.label}${summary ? ` ${summary}` : ""}${entry.error ? ` error=${entry.error}` : ""}\n`)
  }
} finally {
  await browser.close()
}

const evidence = join(outDir, "layout.json")
writeFileSync(evidence, `${JSON.stringify(report, null, 2)}\n`)
const verdict = failed ? "FAIL" : unsure ? "UNSURE" : "PASS"
process.stdout.write(`${verdict} layout evidence=${evidence}\n`)
process.exit(failed ? 1 : unsure ? 2 : 0)
