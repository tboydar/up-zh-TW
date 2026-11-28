#!/usr/bin/env node
// 內容校驗腳本（零相依，僅用 Node 內建模組）。
// 把 MAINTENANCE.md 裡的人工檢查清單落地為可自動執行的校驗：
//   1. 所有 Markdown 內的相對連結與圖片路徑真實存在；
//   2. Docsify 的 `#/...` hash 路由解析到真實檔案；
//   3. 三個 SUMMARY.md 指向的檔案都存在，且中文兩份（根 / docs）條目一致；
//   4. 復刻 MAINTENANCE.md 的陳舊字串掃描（舊日期 / 舊域名 / WIP 等）。
// 任一項失敗即以非 0 結束碼結束，並印出「檔案:行 問題」清單。
//
// 用法：node scripts/check-content.mjs

import { readFileSync, readdirSync, statSync, existsSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, resolve, join, relative, extname } from "node:path";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const DOCS = join(ROOT, "docs");

const errors = [];
const addError = (file, line, msg) =>
  errors.push({ file: relative(ROOT, file), line, msg });

const IGNORE_DIRS = new Set([".git", "node_modules", ".github"]);

/** 遞迴收集指定副檔名的檔案。 */
function walk(dir, exts, out = []) {
  for (const name of readdirSync(dir)) {
    if (IGNORE_DIRS.has(name)) continue;
    const p = join(dir, name);
    const s = statSync(p);
    if (s.isDirectory()) walk(p, exts, out);
    else if (exts.includes(extname(name))) out.push(p);
  }
  return out;
}

const isExternal = (t) => /^(https?:|mailto:|tel:|data:|\/\/)/i.test(t);

/** 把 Docsify 的 `/threads/...` 路由解析為 docs 下的真實檔案路徑。 */
function routeToFile(route) {
  let r = route.replace(/^\//, "");
  if (r === "") return join(DOCS, "README.md");
  const p = join(DOCS, decodeURIComponent(r));
  if (r.endsWith("/")) return join(p, "README.md");
  if (!extname(p)) return p + ".md";
  return p;
}

/**
 * 把一個連結目標解析為應當存在的本地檔案；回傳 null 表示無需校驗
 * （外部連結、頁內錨點、空目標）。
 */
function resolveTarget(file, rawTarget) {
  let t = rawTarget.trim();
  if (!t) return null;
  // 去掉 Markdown 連結裡的可選 title： [x](path "title")
  t = t.replace(/\s+["'].*$/, "").trim();
  if (!t || isExternal(t)) return null;
  if (t.startsWith("#/")) return routeToFile(t.slice(1));
  if (t.startsWith("#")) return null; // 頁內錨點，不校驗
  const pathPart = t.split("#")[0].split("?")[0];
  if (!pathPart) return null;
  try {
    return resolve(dirname(file), decodeURIComponent(pathPart));
  } catch {
    return resolve(dirname(file), pathPart);
  }
}

const MD_LINK_RE = /!?\[[^\]]*\]\(([^)]+)\)/g; // [text](t) 与 ![alt](t)
const HREF_RE = /href\s*=\s*["']([^"']+)["']/gi; // <a href="...">

/** 逐檔案提取連結，跳過圍欄程式碼區塊，校驗本地目標是否存在。 */
function checkLinksInFile(file) {
  const text = readFileSync(file, "utf8");
  const lines = text.split("\n");
  let inFence = false;
  lines.forEach((line, i) => {
    const fenceMatch = line.match(/^\s*(```|~~~)/);
    if (fenceMatch) {
      inFence = !inFence;
      return;
    }
    if (inFence) return;

    const targets = [];
    let m;
    MD_LINK_RE.lastIndex = 0;
    while ((m = MD_LINK_RE.exec(line))) targets.push(m[1]);
    HREF_RE.lastIndex = 0;
    while ((m = HREF_RE.exec(line))) targets.push(m[1]);

    for (const raw of targets) {
      const resolved = resolveTarget(file, raw);
      if (resolved && !existsSync(resolved)) {
        addError(file, i + 1, `連結目標不存在: ${raw} -> ${relative(ROOT, resolved)}`);
      }
    }
  });
}

/** 提取一個 SUMMARY 檔案裡引用的內容檔案（.md），歸一化為 repo 根相對路徑。 */
function summaryTargets(file, prefix) {
  const text = readFileSync(file, "utf8");
  const set = new Set();
  let m;
  MD_LINK_RE.lastIndex = 0;
  while ((m = MD_LINK_RE.exec(text))) {
    const t = m[1].split("#")[0].split("?")[0].trim();
    if (!t || isExternal(t) || t.startsWith("#")) continue;
    if (extname(t) !== ".md") continue;
    // prefix 用於把 docs/SUMMARY 的相對路徑補成 repo 根視角，便於與根 SUMMARY 對比
    const norm = t.startsWith("docs/") ? t : prefix + t;
    set.add(norm);
  }
  return set;
}

/** 校驗根 SUMMARY 與 docs/SUMMARY 引用的中文內容檔案集合一致。 */
function checkSummaryConsistency() {
  const rootSummary = join(ROOT, "SUMMARY.md");
  const docsSummary = join(DOCS, "SUMMARY.md");
  if (!existsSync(rootSummary) || !existsSync(docsSummary)) return;
  const rootSet = summaryTargets(rootSummary, "docs/");
  const docsSet = summaryTargets(docsSummary, "docs/");
  for (const t of rootSet)
    if (!docsSet.has(t))
      addError(rootSummary, 0, `條目存在於根 SUMMARY 但缺失於 docs/SUMMARY: ${t}`);
  for (const t of docsSet)
    if (!rootSet.has(t))
      addError(docsSummary, 0, `條目存在於 docs/SUMMARY 但缺失於根 SUMMARY: ${t}`);
}

/** 復刻 MAINTENANCE.md 的陳舊字串掃描。 */
const STALE_PATTERNS = [
  "2026-03-20",
  "Learning with AI (2026 Edition)",
  "利用 AI 學習（2026 版）",
  "WIP",
  "2025 Note",
  "byoungd.github.io/English-level-up-tips",
];

function checkStaleStrings() {
  const targets = [
    join(ROOT, "README.md"),
    join(ROOT, "SUMMARY.md"),
    ...walk(DOCS, [".md", ".html"]),
  ].filter(existsSync);
  for (const file of targets) {
    const lines = readFileSync(file, "utf8").split("\n");
    lines.forEach((line, i) => {
      for (const pat of STALE_PATTERNS) {
        if (line.includes(pat)) {
          addError(file, i + 1, `命中陳舊字串: "${pat}"`);
        }
      }
    });
  }
}

// ---- 执行 ----
const mdFiles = walk(ROOT, [".md"]);
for (const f of mdFiles) checkLinksInFile(f);
checkSummaryConsistency();
checkStaleStrings();

if (errors.length === 0) {
  console.log(`✓ 內容校驗通過：掃描 ${mdFiles.length} 個 Markdown 檔案，未發現問題。`);
  process.exit(0);
}

console.error(`✗ 發現 ${errors.length} 個問題：\n`);
for (const e of errors) {
  const loc = e.line ? `${e.file}:${e.line}` : e.file;
  console.error(`  ${loc}  ${e.msg}`);
}
process.exit(1);
