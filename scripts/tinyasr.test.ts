import { expect, test } from "bun:test";
import { readFileSync } from "node:fs";
import {
  CURATED_ASR,
  TINYASR,
  gradeFor,
  groupModels,
  picksFor,
} from "../src/lib/models/catalog";

test("the fork suggests the pack only for one supported language", () => {
  for (const language of ["en", "ru", "uk"]) {
    const picks = picksFor([language], () => true);
    expect(picks).toEqual([{ model: TINYASR, role: "pick" }]);
    const groups = groupModels([language], "accelerated", CURATED_ASR, picks);
    expect(groups.picks[0].missing).toEqual([]);
    expect(groups.others.length).toBeGreaterThan(0);
    expect(groups.picks[0].wait).toBeUndefined();
    expect(gradeFor(TINYASR, language).label).toEqual("?");
  }
  for (const languages of [["fr"], ["en", "ru"], ["uk", "fr"]]) {
    expect(picksFor(languages, () => true).map((p) => p.model)).not.toContain(
      TINYASR,
    );
  }
  expect(picksFor(["ru"], (m) => m !== TINYASR).length).toBeGreaterThan(0);
});

test("the native downloader and model card agree on the artifact", () => {
  const manager = readFileSync("src-tauri/src/managers/model.rs", "utf8");
  const asset = TINYASR.files.INT4;
  expect(manager).toContain(asset.filename);
  expect(manager).toContain(asset.sha256);
  expect(manager).toContain(TINYASR.id);
  expect(manager).toContain(TINYASR.description);
  expect(readFileSync("scripts/prepare-tinyasr.py", "utf8")).toContain(
    TINYASR.revision,
  );
});
