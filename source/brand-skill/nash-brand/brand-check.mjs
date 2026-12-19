#!/usr/bin/env node
// Nash brand checker. Zero dependencies.
// Usage: node brand-check.mjs <file-or-folder> [more paths]
// Exits 1 when it finds a rule break. Suppress one line with `brand-ok` in a comment.
import { readFileSync, statSync, readdirSync } from "node:fs";
import { join, extname } from "node:path";

const TOKENS = new Set([
  "#f8fafc", "#e5edf6", "#b1c4dc", "#5a7498", "#314868", "#0b1f3a", "#01051e",
  "#c9ff00", "#193000", "#ff2d55", "#2d7bff", "#fff", "#ffffff", "#000", "#000000",
]);
const CHARTREUSE = /(#c9ff00|--chartreuse-50|rgba?\(\s*201\s*,\s*255\s*,\s*0)/i;
const ALLOWED_FONTS = /host grotesk|geist mono|instrument serif|system-ui|sans-serif|monospace|ui-monospace|georgia|serif|inherit|var\(--font/i;
const TEXT_SELECTOR = /(^|[\s,>+~])(p|em|strong|li|td|th|a|span\.stat|\.stat[\w-]*|\.body[\w-]*|table)\b[^{]*$/i;

const findings = [];
const report = (file, line, rule, text) => findings.push({ file, line, rule, text: text.trim().slice(0, 120) });

function walk(p, out = []) {
  const s = statSync(p);
  if (s.isDirectory()) {
    for (const f of readdirSync(p)) {
      if (f === "node_modules" || f.startsWith(".")) continue;
      walk(join(p, f), out);
    }
  } else if ([".css", ".html", ".js", ".mjs", ".jsx", ".tsx"].includes(extname(p))) out.push(p);
  return out;
}

function checkCss(file, src, offset = 0) {
  const lines = src.split("\n");
  let selector = "";
  lines.forEach((ln, i) => {
    const n = i + 1 + offset;
    if (/brand-ok/.test(ln)) return;
    if (ln.includes("{")) selector = ln.split("{")[0];
    if (CHARTREUSE.test(ln) && !/^\s*--/.test(ln)) {
      if (/:hover/.test(selector)) report(file, n, "chartreuse in a hover rule", ln);
      else if (TEXT_SELECTOR.test(selector.trim()) && /(^|\s)color\s*:/.test(ln))
        report(file, n, "chartreuse as text color on body, emphasis, link or stat", ln);
    }
    for (const hex of ln.match(/#[0-9a-f]{3,8}\b/gi) || []) {
      if (!TOKENS.has(hex.toLowerCase()) && !/^\s*--/.test(ln)) report(file, n, `raw hex ${hex} is not a Nash token`, ln);
    }
    const ff = ln.match(/font-family\s*:\s*([^;]+)/i);
    if (ff && !ff[1].split(",").every((f) => ALLOWED_FONTS.test(f))) report(file, n, "font outside Host Grotesk / Geist Mono / Instrument Serif", ln);
    if (/jolt/i.test(selector + ln) && /animation[^:]*:[^;]*infinite/i.test(ln)) report(file, n, "Jolt must never loop", ln);
    const dur = /jolt/i.test(selector) && ln.match(/animation(?:-duration)?\s*:[^;]*?(\d+)(ms|s)\b/i);
    if (dur) {
      const ms = dur[2] === "s" ? +dur[1] * 1000 : +dur[1];
      if (ms > 600) report(file, n, `Jolt runs ${ms}ms; the spec is 550ms`, ln);
    }
  });
}

const paths = process.argv.slice(2);
if (!paths.length) { console.error("usage: node brand-check.mjs <file-or-folder>"); process.exit(2); }
for (const f of paths.flatMap((p) => walk(p))) {
  const src = readFileSync(f, "utf8");
  if (f.endsWith(".css")) checkCss(f, src);
  else if (f.endsWith(".html")) {
    const re = /<style[^>]*>([\s\S]*?)<\/style>/gi; let m;
    while ((m = re.exec(src))) checkCss(f, m[1], src.slice(0, m.index).split("\n").length);
    // Inline chartreuse on text-level tags
    src.split("\n").forEach((ln, i) => {
      if (/brand-ok/.test(ln)) return;
      if (/<(p|em|strong|li|td|a)\b[^>]*style="[^"]*color\s*:\s*(#c9ff00|var\(--chartreuse-50\))/i.test(ln))
        report(f, i + 1, "inline chartreuse text color", ln);
    });
  }
}

if (!findings.length) { console.log("nash brand-check: clean"); process.exit(0); }
for (const x of findings) console.log(`${x.file}:${x.line}  ${x.rule}\n    ${x.text}`);
console.log(`\nnash brand-check: ${findings.length} finding(s)`);
process.exit(1);
