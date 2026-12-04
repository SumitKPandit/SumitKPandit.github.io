import { chromium } from "playwright";
import { AxeBuilder } from "@axe-core/playwright";
import fs from "node:fs";
import http from "node:http";
import path from "node:path";

const root = path.resolve("_site");
const port = 4173;
const pages = [
  "/",
  "/blog/",
  "/blog/why-i-write-about-engineering-leadership/",
  "/404.html",
];

const types = {
  ".css": "text/css; charset=utf-8",
  ".html": "text/html; charset=utf-8",
  ".jpg": "image/jpeg",
  ".js": "text/javascript; charset=utf-8",
  ".png": "image/png",
  ".svg": "image/svg+xml",
  ".xml": "application/xml; charset=utf-8",
  ".txt": "text/plain; charset=utf-8",
};

const server = http.createServer((request, response) => {
  const url = new URL(request.url, `http://localhost:${port}`);
  let pathname = decodeURIComponent(url.pathname);
  if (pathname.endsWith("/")) pathname += "index.html";

  const file = path.join(root, pathname);
  if (!file.startsWith(root) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
    response.writeHead(404, { "content-type": "text/plain; charset=utf-8" });
    response.end("Not found");
    return;
  }

  response.writeHead(200, {
    "content-type": types[path.extname(file)] || "application/octet-stream",
  });
  fs.createReadStream(file).pipe(response);
});

await new Promise((resolve) => server.listen(port, resolve));

const browser = await chromium.launch();
const context = await browser.newContext({ viewport: { width: 1440, height: 900 } });
let failed = false;

try {
  for (const route of pages) {
    const page = await context.newPage();
    const runtimeErrors = [];

    page.on("pageerror", (error) => runtimeErrors.push(String(error)));
    page.on("console", (message) => {
      if (message.type() === "error") runtimeErrors.push(message.text());
    });

    const response = await page.goto(`http://localhost:${port}${route}`, {
      waitUntil: "networkidle",
    });

    if (!response || response.status() >= 400) {
      console.error(`FAIL ${route}: HTTP ${response ? response.status() : "no response"}`);
      failed = true;
      await page.close();
      continue;
    }

    const results = await new AxeBuilder({ page }).analyze();
    const violations = results.violations.filter((violation) =>
      ["serious", "critical"].includes(violation.impact)
    );

    if (violations.length > 0) {
      failed = true;
      console.error(`FAIL ${route}: ${violations.length} serious/critical a11y violation(s)`);
      for (const violation of violations) {
        console.error(`  - [${violation.impact}] ${violation.id}: ${violation.help}`);
        for (const node of violation.nodes.slice(0, 3)) {
          console.error(`    ${node.target.join(" ")}`);
        }
      }
    } else {
      console.log(`PASS ${route}: no serious/critical a11y violations`);
    }

    const relevantErrors = runtimeErrors.filter(
      (message) => !message.includes("favicon") && !message.includes("fonts.googleapis.com")
    );
    if (relevantErrors.length > 0) {
      failed = true;
      console.error(`FAIL ${route}: runtime errors`);
      for (const message of relevantErrors) console.error(`  - ${message}`);
    }

    await page.close();
  }
} finally {
  await context.close();
  await browser.close();
  await new Promise((resolve) => server.close(resolve));
}

if (failed) process.exit(1);
