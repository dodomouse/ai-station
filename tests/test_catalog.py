"""Regression checks using isolated, offline catalogs and explicit evidence."""

import copy
from datetime import datetime, timezone
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch
import unittest

REPO = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("check_catalog", REPO / "scripts/check_catalog.py")
CHECK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK)
NOW = datetime(2026, 11, 17, 12, tzinfo=timezone.utc)


class CatalogChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "docs").mkdir()
        self.policy = {**CHECK.POLICY, "legacy_admissions": []}
        # Synthetic catalogs have their own immutable ledger. RepositoryChecks
        # below exercises the real digest without this patch.
        ledger = patch.object(CHECK, "LEGACY_SHA256", CHECK.legacy_digest([]))
        ledger.start()
        self.addCleanup(ledger.stop)
        self.data = {
            "evaluated_at": "2026-11-16T00:00:00Z",
            "eligibility": {"status": "eligible", "reasons": []},
            "metadata": {
                "id": "example", "name": "Example", "repository": "owner/example",
                "repo_node_id": "R_example", "category": "ai",
                "summary": {"zh-CN": "示例", "en": "Example"},
                "ai_task_relevance": {"supports_ai_tasks": True,
                    "reason": {"zh-CN": "为智能体提供查询接口。", "en": "Provides a query interface for agents."},
                    "source_url": "https://github.com/owner/example#readme"},
                "activity_evidence": [{"type": "commit", "qualifies": True,
                    "url": "https://github.com/owner/example/commit/" + "c" * 40,
                    "occurred_at": "2026-11-15T00:00:00Z",
                    "reason": {"zh-CN": "机器人更新了文档链接。", "en": "A bot updated documentation links."}}],
            },
            "snapshot": {"full_name": "owner/example", "repo_node_id": "R_example", "stargazers_count": 1000,
                "archived": False, "disabled": False, "visibility": "public", "last_success_at": "2026-11-16T00:00:00Z"},
        }
        self.write_catalog()

    def write_catalog(self, records=None):
        records = records if records is not None else [self.data]
        for path in (self.root / "docs").glob("*.md"):
            path.unlink()
        for index, data in enumerate(records):
            metadata = data.get("metadata") if isinstance(data.get("metadata"), dict) else {}
            snapshot = data.get("snapshot") if isinstance(data.get("snapshot"), dict) else {}
            name = metadata.get("id", "example" if index == 0 else "other")
            stars = snapshot.get("stargazers_count", 1000)
            evaluated = data.get("evaluated_at", "")
            text = f"""# Example
[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | {stars} |
| 评估时间 / Evaluated at | {evaluated} |
## 中文
示例。
## English
Example. [Evidence](#review-evidence)
## Review evidence
<details>
<summary>Evidence</summary>

```json
{json.dumps(data, ensure_ascii=False, indent=2)}
```
</details>
"""
            (self.root / "docs" / (name + ".md")).write_text(text, encoding="utf-8")
        for name, anchor, other, language in (
            ("README.md", "english", "README.zh-CN.md", "简体中文"),
            ("README.zh-CN.md", "中文", "README.md", "English"),
        ):
            count = len(records)
            en = name == "README.md"
            lang = "en" if en else "zh-CN"
            label, unit = ("AI tools", "projects") if en else ("AI 工具", "项")
            intro = f"The catalog contains {count} projects." if en else f"现有 **{count} 个已收录项目**。"
            browse = f"Each of the {count} projects appears once." if en else f"{count} 个项目按主要用途各列一次。"
            heading = f"Included ({count})" if en else f"已收录（{count}）"
            featured = records[0].get("metadata")
            first = featured.get("id", "example") if isinstance(featured, dict) else "example"
            text = f"""# Catalog
<a href="{other}">{language}</a>

{intro}
<img src="https://img.shields.io/badge/included-{count}-blue" alt="{count} included projects" />
<img src="https://img.shields.io/badge/categories-1-blue" alt="1 categories" />
<a id="featured"></a>
[Featured](docs/{first}.md#{anchor})
<a id="categories"></a>
{browse}
| [{label}](#included-ai) | {"Models" if en else "模型"} | [{count}](#included-ai) |
<a id="included"></a>

## {heading}
<a id="included-ai"></a>

<details>
<summary><strong>{label}</strong> · {count} {unit}</summary>

{CHECK.TABLE_HEADERS[lang]}
| --- | --- | --- | ---: |
"""
            for index, data in enumerate(records):
                metadata = data.get("metadata") if isinstance(data.get("metadata"), dict) else {}
                snapshot = data.get("snapshot") if isinstance(data.get("snapshot"), dict) else {}
                entry = metadata.get("id", "example" if index == 0 else "other")
                title = metadata.get("name", "") if en else metadata.get("name_zh", metadata.get("name", ""))
                purpose = metadata.get("summary", {}).get(lang, "")
                text += f"| [{title}](docs/{entry}.md#{anchor}) | {purpose} | {label} | {snapshot.get('stargazers_count', 1000)} |\n"
            (self.root / name).write_text(text + "\n</details>\n", encoding="utf-8")
        (self.root / "catalog-policy.json").write_text(json.dumps(self.policy), encoding="utf-8")

    def change(self, path, old, new):
        file = self.root / path
        text = file.read_text(encoding="utf-8")
        self.assertIn(old, text)
        file.write_text(text.replace(old, new), encoding="utf-8")

    def errors(self):
        return CHECK.check_catalog(self.root, now=getattr(self, "now", NOW))

    def assert_error(self, fragment):
        errors = self.errors()
        self.assertTrue(any(fragment in e for e in errors), (fragment, errors))

    def assert_valid(self):
        self.assertEqual([], self.errors())

    def growth(self, start=499, end=999, start_at="2026-10-16T00:00:00Z", end_at="2026-11-16T00:00:00Z"):
        self.data["snapshot"]["stargazers_count"] = end
        self.data["metadata"]["star_growth_evidence"] = {
            "start_at": start_at, "end_at": end_at, "start_stars": start, "end_stars": end,
            "source_url": "https://api.github.com/repos/owner/example",
            "baseline_source_url": f"https://example.org/snapshots/owner-example-{start_at[:10]}.json",
        }

    def weekly_growth(self):
        self.growth(799, 999, start_at="2026-11-09T00:00:00Z")
        growth = self.data["metadata"]["star_growth_evidence"]
        growth.update(
            window="7d",
            repo_node_id="R_example",
            artifact_url="https://github.com/owner/example/blob/" + "a" * 40 + "/src/query.py",
            entrypoint="python src/query.py --help",
            reusable_artifact={"zh-CN": "命令行查询工具", "en": "A command-line query tool"},
        )
        return growth

    def make_legacy(self):
        self.policy["legacy_admissions"] = [{k: self.data["metadata"][k] for k in ("id", "repository", "repo_node_id")}]
        self.policy["legacy_admissions"][0]["baseline_evaluated_at"] = self.data["evaluated_at"]
        record = self.policy["legacy_admissions"][0]
        CHECK.LEGACY_SHA256 = CHECK.legacy_digest([tuple(record.values())])
        self.data["metadata"].pop("ai_task_relevance")
        self.data["metadata"]["activity_evidence"] = []
        self.data["snapshot"]["stargazers_count"] = 2

    def make_scm_exception(self):
        self.now = datetime(2026, 11, 17, 16, tzinfo=timezone.utc)
        self.data["evaluated_at"] = "2026-11-17T15:22:59Z"
        self.data["metadata"].update(id="scm", name="SCM", repository="allenv0/SCM", repo_node_id="R_kgDOU6YAgA")
        self.data["metadata"]["ai_task_relevance"]["source_url"] = "https://github.com/allenv0/SCM#readme"
        self.data["metadata"]["activity_evidence"][0]["url"] = "https://github.com/allenv0/SCM/commit/" + "c" * 40
        self.data["snapshot"].update(full_name="allenv0/SCM", repo_node_id="R_kgDOU6YAgA",
                                     stargazers_count=529, last_success_at="2026-11-17T15:22:30Z")
        self.data["eligibility"].update(admission_basis="user_directed_exception", exception_id="scm-star-2026-11-17")
        self.policy["explicit_admissions"] = [{
            "exception_id": "scm-star-2026-11-17", "id": "scm",
            "repository": "allenv0/SCM", "repo_node_id": "R_kgDOU6YAgA",
            "baseline_evaluated_at": "2026-11-17T15:22:59Z",
            "waived_criteria": ["star_threshold"],
            "authorization": {"type": "explicit_user_request", "instruction": "正式收录SCM",
                              "recorded_at": "2026-11-17T15:22:59Z"},
            "reason": {"zh-CN": "用户指定本次收录；529 Star，月净增未核实。",
                       "en": "Included at the user's request for this review; 529 Stars, monthly growth unverified."},
        }]

    def make_sfx_kit_review(self):
        self.now = datetime(2027, 5, 1, tzinfo=timezone.utc)
        self.data["evaluated_at"] = "2027-04-30T00:00:00Z"
        record = copy.deepcopy(CHECK.SFX_KIT_ACTIVITY_EXCEPTION)
        self.policy["activity_window_exceptions"] = [record]
        self.data["eligibility"].update(admission_basis="total_stars",
                                        activity_window_exception=record["exception_id"])
        meta = self.data["metadata"]
        meta.update(id="sfx-kit", repository="wyzowl/sfx-kit", repo_node_id="R_kgDOVPt-AQ")
        meta["ai_task_relevance"]["source_url"] = "https://github.com/wyzowl/sfx-kit/blob/main/GUIDE.md"
        meta["activity_evidence"][0].update(
            url="https://github.com/wyzowl/sfx-kit/commit/92780e7ab0cdfb557497a988089c47f46e8c7412",
            occurred_at="2026-10-20T07:49:06Z")
        self.data["snapshot"].update(full_name=meta["repository"], repo_node_id=meta["repo_node_id"],
                                     last_success_at="2027-04-29T23:50:00Z")

    def test_sfx_kit_accepts_old_activity_only_with_registered_disclosure(self):
        self.make_sfx_kit_review()
        self.write_catalog()
        self.assert_valid()
        self.data["eligibility"].pop("activity_window_exception")
        self.write_catalog()
        self.assert_error("requires recent activity evidence")
        self.make_sfx_kit_review()
        self.policy.pop("activity_window_exceptions")
        self.write_catalog()
        self.assert_error("activity window exception is not authorized")
        self.make_sfx_kit_review()
        self.policy["activity_window_exceptions"][0]["waived_criteria"].append("star_threshold")
        self.write_catalog()
        self.assert_error("unauthorized activity_window_exceptions")
        self.assert_error("requires recent activity evidence")

    def test_sfx_kit_waiver_is_bound_to_repository_identity(self):
        for key, value in (("id", "copy"), ("repository", "owner/copy"),
                           ("repo_node_id", "R_copy"), ("current_repository", "owner/copy")):
            with self.subTest(key=key):
                self.make_sfx_kit_review()
                self.data["metadata"][key] = value
                self.write_catalog()
                self.assert_error("activity window exception is not authorized")

    def test_sfx_kit_waiver_preserves_other_checks(self):
        self.make_sfx_kit_review()
        self.data["snapshot"]["stargazers_count"] = 999
        self.data["metadata"]["ai_task_relevance"]["supports_ai_tasks"] = False
        self.data["metadata"]["activity_evidence"][0]["occurred_at"] = "2027-04-30T01:00:00Z"
        self.write_catalog()
        self.assert_error("1000 Stars or qualifying monthly growth")
        self.assert_error("must explicitly support AI tasks")
        self.assert_error("activity cannot occur after its evaluation")
        self.assert_error("activity evidence is still required")
        self.data["metadata"]["activity_evidence"] = []
        self.write_catalog()
        self.assert_error("activity evidence is still required")

    def test_scm_explicit_admission_waives_star_requirement(self):
        self.make_scm_exception()
        self.write_catalog()
        self.assert_valid()
        self.assertNotIn("star_growth_evidence", self.data["metadata"])
        # A registered approval is not an implicit waiver: the entry must disclose it.
        self.data["eligibility"].pop("exception_id")
        self.data["eligibility"].pop("admission_basis")
        self.write_catalog()
        self.assert_error("1000 Stars or qualifying monthly growth")

    def test_scm_exception_requires_valid_authorization_and_bilingual_reason(self):
        self.make_scm_exception()
        good = copy.deepcopy(self.policy)
        cases = [
            ("authorization", None, "authorization must be dict"),
            ("authorization", {}, "instruction must be str"),
            ("authorization", {"type": "inferred", "instruction": "正式收录SCM",
                               "recorded_at": "2026-11-17T15:22:59Z"}, "authorization type is not authorized"),
            ("authorization", {"type": "explicit_user_request", "instruction": "add anything",
                               "recorded_at": "2026-11-17T15:22:59Z"}, "instruction is not authorized"),
            ("authorization", {"type": "explicit_user_request", "instruction": "正式收录SCM",
                               "recorded_at": "2027-01-01T00:00:00Z"}, "recorded_at must not be in the future"),
            ("reason", {"zh-CN": "说明"}, "en must be str"),
            ("reason", {"zh-CN": " ", "en": "Explanation"}, "zh-CN must not be empty"),
        ]
        for key, value, message in cases:
            with self.subTest(key=key, value=value):
                self.policy = copy.deepcopy(good)
                self.policy["explicit_admissions"][0][key] = value
                self.write_catalog()
                self.assert_error(message)
                self.assert_error("not registered with valid authorization")
                self.assert_error("1000 Stars or qualifying monthly growth")

    def test_scm_exception_policy_cannot_expand_authorized_scope(self):
        self.make_scm_exception()
        good = copy.deepcopy(self.policy)
        for field, value in [("exception_id", "another-exception"), ("id", "another-id"),
                ("repository", "other/repo"), ("repo_node_id", "R_other"),
                ("baseline_evaluated_at", "2026-11-17T15:22:58Z")]:
            with self.subTest(field=field):
                self.policy = copy.deepcopy(good)
                self.policy["explicit_admissions"][0][field] = value
                self.write_catalog()
                self.assert_error(f"explicit admission {field} is not authorized")
                self.assert_error("1000 Stars or qualifying monthly growth")
        for waived in ([], ["activity"], ["star_threshold", "activity"], "star_threshold"):
            with self.subTest(waived=waived):
                self.policy = copy.deepcopy(good)
                self.policy["explicit_admissions"][0]["waived_criteria"] = waived
                self.write_catalog()
                self.assert_error("may waive only star_threshold")
                self.assert_error("1000 Stars or qualifying monthly growth")

    def test_scm_exception_cannot_be_claimed_by_other_identity(self):
        self.make_scm_exception()
        good = copy.deepcopy(self.data)
        for field, value in [("id", "other-id"), ("repository", "other/repo"), ("repo_node_id", "R_other")]:
            with self.subTest(field=field):
                self.data = copy.deepcopy(good)
                self.data["metadata"][field] = value
                if field == "repository":
                    self.data["snapshot"]["full_name"] = value
                    self.data["metadata"]["activity_evidence"][0]["url"] = "https://github.com/other/repo/commit/" + "c" * 40
                if field == "repo_node_id":
                    self.data["snapshot"]["repo_node_id"] = value
                self.write_catalog()
                self.assert_error("explicit admission identity mismatch")
                self.assert_error("1000 Stars or qualifying monthly growth")

    def test_scm_exception_requires_matching_entry_claim_and_registration(self):
        self.make_scm_exception()
        good = copy.deepcopy(self.data)
        for field, value in [("exception_id", "unknown"), ("exception_id", None),
                             ("exception_id", []), ("admission_basis", "total_stars")]:
            with self.subTest(field=field, value=value):
                self.data = copy.deepcopy(good)
                self.data["eligibility"][field] = value
                self.write_catalog()
                self.assert_error("1000 Stars or qualifying monthly growth")
        self.data = good
        self.policy.pop("explicit_admissions")
        self.write_catalog()
        self.assert_error("not registered with valid authorization")
        self.assert_error("1000 Stars or qualifying monthly growth")

    def test_scm_exception_does_not_survive_reassessment(self):
        self.make_scm_exception()
        self.data["evaluated_at"] = "2026-11-17T15:23:00Z"
        self.write_catalog()
        self.assert_error("only to its authorized evaluation time")
        self.assert_error("1000 Stars or qualifying monthly growth")
        # The same repository can be reassessed under the ordinary policy.
        self.data["eligibility"].pop("admission_basis")
        self.data["eligibility"].pop("exception_id")
        self.data["snapshot"]["stargazers_count"] = 1000
        self.write_catalog()
        self.assert_valid()

    def test_scm_exception_does_not_waive_ai_or_recent_activity(self):
        self.make_scm_exception()
        good = copy.deepcopy(self.data)
        self.data["metadata"]["ai_task_relevance"]["supports_ai_tasks"] = False
        self.write_catalog()
        self.assert_error("explicitly support AI tasks")
        self.data = copy.deepcopy(good)
        self.data["metadata"]["activity_evidence"] = []
        self.write_catalog()
        self.assert_error("requires recent activity")
        for date in ("2026-08-16T23:59:59Z", "2026-11-17T15:23:00Z"):
            with self.subTest(date=date):
                self.data = copy.deepcopy(good)
                self.data["metadata"]["activity_evidence"][0]["occurred_at"] = date
                self.write_catalog()
                self.assert_error("three-calendar-month evaluation window")

    def test_scm_exception_preserves_snapshot_and_declared_growth_checks(self):
        self.make_scm_exception()
        good = copy.deepcopy(self.data)
        for key, value, message in [("stargazers_count", True, "stargazers_count must be int"),
                                   ("repo_node_id", "R_other", "snapshot identity differs"),
                                   ("last_success_at", "2027-01-01T00:00:00Z", "must not be in the future")]:
            with self.subTest(key=key):
                self.data = copy.deepcopy(good)
                self.data["snapshot"][key] = value
                self.write_catalog()
                self.assert_error(message)
        self.data = good
        self.data["metadata"]["star_growth_evidence"] = {}
        self.write_catalog()
        self.assert_error("baseline_source_url must be str")

    def test_scm_exception_rejects_duplicate_or_malformed_registration(self):
        self.make_scm_exception()
        record = copy.deepcopy(self.policy["explicit_admissions"][0])
        for records, message in [({}, "explicit_admissions must be list"),
                                 ([None], "exception_id must be str"),
                                 ([record, record], "duplicate explicit admission")]:
            with self.subTest(records=records):
                self.policy["explicit_admissions"] = records
                self.write_catalog()
                self.assert_error(message)

    def test_scm_exception_cannot_be_used_before_authorization(self):
        self.make_scm_exception()
        self.now = datetime(2026, 11, 17, 15, 22, 58, tzinfo=timezone.utc)
        self.write_catalog()
        self.assert_error("explicit baseline_evaluated_at must not be in the future")
        self.assert_error("explicit authorization.recorded_at must not be in the future")
        self.assert_error("not registered with valid authorization")

    def test_code2video_nano_explicit_admission_is_bound_to_identity_and_time(self):
        self.now = datetime(2026, 12, 23, 15, tzinfo=timezone.utc)
        self.data["evaluated_at"] = "2026-12-23T14:56:45Z"
        self.data["metadata"].update(
            id="code2video-nano",
            name="code2video-nano",
            repository="nanolize/code2video-nano",
            repo_node_id="R_kgDOWY2c3g",
        )
        self.data["metadata"]["ai_task_relevance"]["source_url"] = "https://github.com/nanolize/code2video-nano/blob/main/README.md"
        self.data["metadata"]["activity_evidence"][0].update(
            url="https://github.com/nanolize/code2video-nano/commit/" + "a" * 40,
            occurred_at="2026-12-18T19:24:57Z",
        )
        self.data["snapshot"].update(
            full_name="nanolize/code2video-nano",
            repo_node_id="R_kgDOWY2c3g",
            stargazers_count=26,
            last_success_at="2026-12-23T14:56:45Z",
        )
        self.data["eligibility"].update(
            admission_basis="user_directed_exception",
            exception_id="code2video-nano-star-2026-12-23",
        )
        self.policy["explicit_admissions"] = [{
            **CHECK.CODE2VIDEO_NANO_STAR_EXCEPTION,
            "waived_criteria": ["star_threshold"],
            "authorization": dict(CHECK.CODE2VIDEO_NANO_STAR_AUTHORIZATION),
            "reason": {
                "zh-CN": "用户明确指令豁免本次 Star 门槛并单独收录；26 Star。",
                "en": "Included under an explicit user-directed Star-threshold waiver; 26 Stars.",
            },
        }]
        self.write_catalog()
        self.assert_valid()
        self.data["evaluated_at"] = "2026-12-23T14:56:46Z"
        self.write_catalog()
        self.assert_error("only to its authorized evaluation time")
        self.assert_error("1000 Stars or qualifying monthly growth")

    def test_legacy_reassessment_must_meet_current_policy(self):
        original = copy.deepcopy(self.data)
        self.make_legacy()
        self.data["evaluated_at"] = "2026-11-17T00:00:00Z"
        self.write_catalog()
        self.assert_error("ai_task_relevance must be dict")
        self.assert_error("1000 Stars or qualifying monthly growth")
        self.assert_error("requires recent activity evidence")
        self.assertFalse(any("legacy admission identity mismatch" in error for error in self.errors()))
        self.data["metadata"] = original["metadata"]
        self.data["snapshot"]["stargazers_count"] = 1000
        self.write_catalog()
        self.assert_valid()

    def test_legacy_baseline_is_required_and_must_be_valid(self):
        self.make_legacy()
        baseline = self.policy["legacy_admissions"][0]
        for value in [None, True, "not-a-date", "2026-11-16T00:00:00", "2027-01-01T00:00:00Z"]:
            with self.subTest(value=value):
                baseline["baseline_evaluated_at"] = value
                self.write_catalog()
                self.assert_error("baseline_evaluated_at")

    def test_valid_unlicensed_entry_is_read_only(self):
        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assert_valid()
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()})

    def test_license_fields_are_not_admission_requirements(self):
        self.data["metadata"]["license_review"] = {"osi_approved": False, "spdx": "LicenseRef-Proprietary", "source_url": None}
        self.data["snapshot"]["license_sha256"] = "not-a-digest"
        self.write_catalog()
        self.assert_valid()

    def test_total_star_boundary(self):
        self.assert_valid()  # Exactly 1000 does not need a growth record.
        self.data["snapshot"]["stargazers_count"] = 999
        self.write_catalog()
        self.assert_error("1000 Stars or qualifying monthly growth")

    def test_growth_boundary(self):
        self.growth(499, 999)
        self.write_catalog()
        self.assert_valid()  # Exactly 500 net new Stars.
        self.growth(500, 999)
        self.write_catalog()
        self.assert_error("at least 500 net Stars")

    def test_growth_window_requires_a_recognized_string_when_present(self):
        self.growth()
        growth = self.data["metadata"]["star_growth_evidence"]
        growth["window"] = "1m"
        self.write_catalog()
        self.assert_valid()
        for window in ("", "30d", "7D", 7, True, None, [], {}):
            with self.subTest(window=window):
                growth["window"] = window
                self.write_catalog()
                self.assert_error("window")

    def test_weekly_growth_boundary_and_exact_elapsed_time(self):
        growth = self.weekly_growth()
        self.write_catalog()
        self.assert_valid()  # 200 net Stars over 168 hours.
        growth["start_at"] = "2026-11-08T19:00:00-05:00"
        self.write_catalog()
        self.assert_valid()
        growth["start_stars"] = 800
        self.write_catalog()
        self.assert_error("at least 200 net Stars")
        growth["start_stars"] = 799
        for start in ("2026-11-08T23:59:59Z", "2026-11-09T00:00:01Z"):
            with self.subTest(start=start):
                growth["start_at"] = start
                self.write_catalog()
                self.assert_error("exactly seven days")

    def test_weekly_growth_requires_both_snapshots_and_artifact_evidence(self):
        for key in self.weekly_growth():
            with self.subTest(key=key):
                self.weekly_growth().pop(key)
                self.write_catalog()
                if key == "window":
                    self.assert_error("one calendar month")
                else:
                    self.assert_error(key)
        self.weekly_growth()
        self.data.pop("snapshot")
        self.write_catalog()
        self.assert_error("snapshot must be dict")

    def test_weekly_growth_requires_matching_snapshot_and_reusable_artifact(self):
        cases = [
            ("start_stars", False, "start_stars must be int"),
            ("end_stars", True, "end_stars must be int"),
            ("end_stars", 998, "match snapshot Stars"),
            ("end_at", "2026-11-15T23:59:59Z", "match snapshot"),
            ("repo_node_id", "R_other", "repo_node_id"),
            ("entrypoint", "  ", "entrypoint"),
            ("entrypoint", True, "entrypoint"),
            ("reusable_artifact", {"zh-CN": "工具"}, "en must be str"),
            ("reusable_artifact", {"en": "Tool", "zh-CN": " "}, "zh-CN must not be empty"),
        ]
        for key, value, message in cases:
            with self.subTest(key=key, value=value):
                self.weekly_growth()[key] = value
                self.write_catalog()
                self.assert_error(message)
        self.weekly_growth()
        self.data["evaluated_at"] = "2026-11-17T00:00:00Z"
        self.write_catalog()
        self.assert_error("end_at must be on the evaluation's UTC date")

    def test_weekly_artifact_must_identify_a_pinned_file_or_specific_release(self):
        growth = self.weekly_growth()
        base = "https://github.com/owner/example/"
        for tail in ("releases/tag/v1.0", "releases/123", "blob/" + "A" * 40 + "/src/main.py#L1"):
            with self.subTest(tail=tail):
                growth["artifact_url"] = base.replace("owner/example", "Owner/EXAMPLE") + tail
                self.write_catalog()
                self.assert_valid()
        for url in (
            "https://github.com/owner/other/releases/tag/v1.0",
            "https://github.com.evil.example/owner/example/releases/123",
            "http://github.com/owner/example/releases/123",
            base + "releases/latest", base + "releases/0", base + "releases/tag/",
            base + "blob/main/README.md", base + "blob/" + "a" * 39 + "/query.py",
            base + "blob/" + "a" * 40, base + "blob/" + "g" * 40 + "/query.py",
            base + "blob/" + "a" * 40 + "/%2e%2e/query.py",
        ):
            with self.subTest(url=url):
                growth["artifact_url"] = url
                self.write_catalog()
                self.assert_error("artifact_url")

    def test_total_stars_do_not_excuse_invalid_declared_weekly_growth(self):
        growth = self.weekly_growth()
        self.data["snapshot"]["stargazers_count"] = growth["end_stars"] = 1000
        growth["start_stars"] = 801
        self.write_catalog()
        self.assert_error("at least 200 net Stars")

    def test_growth_has_exact_snapshot_and_calendar_binding(self):
        self.growth()
        good = copy.deepcopy(self.data)
        cases = [("end_at", "2026-11-15T00:00:00Z", "match snapshot"),
                 ("start_at", "2026-10-17T00:00:00Z", "one calendar month"),
                 ("end_stars", 998, "match snapshot Stars")]
        for key, value, message in cases:
            with self.subTest(key=key):
                self.data = copy.deepcopy(good)
                self.data["metadata"]["star_growth_evidence"][key] = value
                self.write_catalog()
                self.assert_error(message)

    def test_growth_rejects_a_past_month_unrelated_to_evaluation(self):
        self.data["snapshot"]["last_success_at"] = "2026-08-16T00:00:00Z"
        self.growth(start_at="2026-07-16T00:00:00Z", end_at="2026-08-16T00:00:00Z")
        self.write_catalog()
        self.assert_error("end_at must be on the evaluation's UTC date")
        self.assert_error("1000 Stars or qualifying monthly growth")

    def test_growth_accepts_earlier_snapshot_on_same_utc_review_date(self):
        self.data["evaluated_at"] = "2026-11-16T18:00:00Z"
        # The local calendar date differs; both timestamps are November 16 UTC.
        self.data["snapshot"]["last_success_at"] = "2026-11-17T01:00:00+08:00"
        self.growth(start_at="2026-10-16T17:00:00Z", end_at="2026-11-16T17:00:00Z")
        self.write_catalog()
        self.assert_valid()

    def test_total_star_route_has_no_snapshot_freshness_threshold(self):
        self.data["snapshot"]["last_success_at"] = "2026-08-16T00:00:00Z"
        self.write_catalog()
        self.assert_valid()  # 1000 total Stars; the monthly-growth route is unused.

    def test_growth_clamps_calendar_month_end_not_thirty_days(self):
        self.data["evaluated_at"] = self.data["snapshot"]["last_success_at"] = "2025-03-31T00:00:00Z"
        self.data["metadata"]["activity_evidence"][0]["occurred_at"] = "2025-03-30T00:00:00Z"
        self.growth(start_at="2025-02-28T00:00:00Z", end_at="2025-03-31T00:00:00Z")
        self.write_catalog()
        self.assert_valid()
        self.data["metadata"]["star_growth_evidence"]["start_at"] = "2025-03-01T00:00:00Z"
        self.write_catalog()
        self.assert_error("one calendar month")

    def test_growth_rejects_missing_sources_boolean_and_negative_counts(self):
        self.growth()
        good = copy.deepcopy(self.data)
        for key, value, message in [("source_url", "", "source_url"), ("baseline_source_url", None, "baseline_source_url"),
                ("source_url", "not-a-url", "HTTP(S)"), ("start_stars", True, "start_stars must be int"),
                ("end_stars", False, "end_stars must be int"), ("start_stars", -1, "must not be negative")]:
            with self.subTest(key=key, value=value):
                self.data = copy.deepcopy(good)
                self.data["metadata"]["star_growth_evidence"][key] = value
                self.write_catalog()
                self.assert_error(message)

    def test_growth_rejects_future_dates(self):
        self.growth(start_at="2027-01-16T00:00:00Z", end_at="2027-02-16T00:00:00Z")
        self.write_catalog()
        self.assert_error("start_at must not be in the future")
        self.assert_error("end_at must not be in the future")

    def test_ai_relevance_requires_true_bilingual_reason_and_source(self):
        good = copy.deepcopy(self.data)
        for field, value, message in [("supports_ai_tasks", False, "explicitly support AI tasks"),
                ("supports_ai_tasks", 1, "must be bool"), ("reason", {"zh-CN": "说明", "en": " "}, "en must not be empty"),
                ("source_url", "", "source_url")]:
            with self.subTest(field=field):
                self.data = copy.deepcopy(good)
                self.data["metadata"]["ai_task_relevance"][field] = value
                self.write_catalog()
                self.assert_error(message)
        self.data["metadata"].pop("ai_task_relevance")
        self.write_catalog()
        self.assert_error("ai_task_relevance must be dict")

    def test_docs_bots_issues_prs_and_releases_are_activity(self):
        for kind, tail in [("commit", "commit/" + "a" * 40), ("PR", "pull/12"),
                ("pull_request", "pull/13"), ("issue", "issues/15"), ("release", "releases/tag/v1.0")]:
            with self.subTest(kind=kind):
                activity = self.data["metadata"]["activity_evidence"][0]
                activity.update(type=kind, url="https://github.com/owner/example/" + tail)
                self.write_catalog()
                self.assert_valid()
        self.data["metadata"]["activity_evidence"][0].update(type="issue", url="https://api.github.com/repos/owner/example/issues/15")
        self.write_catalog()
        self.assert_valid()

    def test_activity_requires_traceable_matching_event(self):
        good = copy.deepcopy(self.data)
        cases = [("type", "push", "activity type"), ("url", "https://github.com/unrelated/repo/issues/1", "matching repository event"),
                 ("occurred_at", "2026-11-15", "ISO timestamp"), ("reason", {"zh-CN": "说明"}, "en must be str"),
                 ("qualifies", "true", "qualifies must be bool")]
        for key, value, message in cases:
            with self.subTest(key=key):
                self.data = copy.deepcopy(good)
                self.data["metadata"]["activity_evidence"][0][key] = value
                self.write_catalog()
                self.assert_error(message)
        self.data["metadata"]["activity_evidence"] = []
        self.write_catalog()
        self.assert_error("requires recent activity")

    def test_activity_calendar_window_includes_cutoff_date(self):
        activity = self.data["metadata"]["activity_evidence"][0]
        activity["occurred_at"] = "2026-08-16T00:00:00Z"
        self.write_catalog()
        self.assert_valid()
        for value in ("2026-08-15T23:59:59Z", "2026-11-16T00:00:01Z"):
            activity["occurred_at"] = value
            self.write_catalog()
            self.assert_error("three-calendar-month")

    def test_activity_month_end_clamp_and_review_order(self):
        self.data["evaluated_at"] = self.data["snapshot"]["last_success_at"] = "2025-05-31T12:00:00Z"
        activity = self.data["metadata"]["activity_evidence"][0]
        activity["occurred_at"] = "2025-02-28T00:00:00Z"
        self.write_catalog()
        self.assert_valid()
        activity["reviewed_at"] = "2025-02-27T00:00:00Z"
        self.write_catalog()
        self.assert_error("after its review")

    def test_explicit_legacy_exemption_preserves_unreviewed_entry(self):
        self.make_legacy()
        self.write_catalog()
        self.assert_valid()
        self.data["metadata"].pop("activity_evidence")
        self.write_catalog()
        self.assert_valid()

    def test_legacy_cannot_be_forged_using_any_single_identifier(self):
        self.make_legacy()
        original = copy.deepcopy(self.data)
        for field, value in [("id", "new-id"), ("repository", "different/repository"), ("repo_node_id", "R_different")]:
            with self.subTest(field=field):
                self.data = copy.deepcopy(original)
                self.data["metadata"][field] = value
                if field == "repository":
                    self.data["snapshot"]["full_name"] = value
                if field == "repo_node_id":
                    self.data["snapshot"]["repo_node_id"] = value
                self.write_catalog()
                self.assert_error("legacy admission identity mismatch")
                self.assert_error("ai_task_relevance")
                self.assert_error("requires recent activity")

    def test_unregistered_legacy_claim_has_no_effect(self):
        self.data["metadata"]["legacy"] = True
        self.data["metadata"].pop("ai_task_relevance")
        self.data["snapshot"]["stargazers_count"] = 1
        self.write_catalog()
        self.assert_error("ai_task_relevance")
        self.assert_error("1000 Stars or qualifying monthly growth")

    def test_policy_is_required_and_cannot_weaken_thresholds(self):
        (self.root / "catalog-policy.json").unlink()
        self.assert_error("cannot read policy")
        for field, value in [("min_stars", 0), ("schema_version", True), ("activity_months", 12),
                ("min_star_growth", 1), ("star_growth_days", 8), ("min_weekly_star_growth", 199),
                ("license_required", True), ("legacy_admissions", {})]:
            with self.subTest(field=field):
                self.policy = {**CHECK.POLICY, "legacy_admissions": []}
                self.policy[field] = value
                self.write_catalog()
                self.assert_error(field)

    def test_policy_rejects_duplicate_legacy_identities(self):
        self.make_legacy()
        self.policy["legacy_admissions"] *= 2
        self.write_catalog()
        self.assert_error("duplicate legacy identity")

    def test_candidates_rejected_even_for_legacy(self):
        self.make_legacy()
        self.data["eligibility"] = {"status": "needs_review", "reasons": ["historical"]}
        self.write_catalog()
        self.assert_error("all catalog entries must have eligible status")
        self.change("README.md", "## Included (1)", "## Included (1)\n## Candidates (0)")
        self.assert_error("candidate sections")

    def test_candidate_badges_and_four_column_navigation_rejected(self):
        self.change("README.md", "# Catalog", "# Catalog\n![Candidates](https://img.shields.io/badge/candidates-0-blue)")
        self.assert_error("candidate sections")
        self.change("README.zh-CN.md", "| 模型 | [1](#included-ai) |", "| 模型 | [1](#included-ai) | 0 |")
        self.assert_error("navigation must have three columns")

    def test_boolean_stars_and_duplicate_json_keys_rejected(self):
        self.data["snapshot"]["stargazers_count"] = True
        self.write_catalog()
        self.assert_error("stargazers_count must be int")
        self.change("docs/example.md", '"status": "eligible",', '"status": "eligible", "status": "unknown",')
        self.assert_error("duplicate JSON key")

    def test_malformed_fields_report_errors_without_crashing(self):
        original = copy.deepcopy(self.data)
        for key, replacement in [("metadata", []), ("snapshot", "wrong"), ("eligibility", None)]:
            with self.subTest(key=key):
                self.data = copy.deepcopy(original)
                self.data[key] = replacement
                self.write_catalog()
                self.assert_error(key + " must be dict")

    def test_repository_state_does_not_add_admission_conditions(self):
        for key, value in [("archived", True), ("disabled", True), ("visibility", "private")]:
            with self.subTest(key=key):
                old = self.data["snapshot"][key]
                self.data["snapshot"][key] = value
                self.write_catalog()
                self.assert_valid()
                self.data["snapshot"][key] = old

    def test_timestamps_and_snapshot_window(self):
        for value, message in [("not-a-date", "ISO timestamp"), ("2026-11-16T00:00:00", "ISO timestamp"),
                ("2026-11-16T00:00:01Z", "must not be later than evaluation"),
                ("2027-01-01T00:00:00Z", "must not be in the future")]:
            with self.subTest(value=value):
                self.data["snapshot"]["last_success_at"] = value
                self.write_catalog()
                self.assert_error(message)
        self.data["snapshot"]["last_success_at"] = "2026-08-01T00:00:00Z"
        self.write_catalog()
        self.assert_valid()

    def test_broken_link_and_anchor(self):
        self.change("README.md", "docs/example.md#english", "docs/missing.md#english")
        self.assert_error("broken local link")
        self.change("README.md", "docs/missing.md#english", "docs/example.md#missing")
        self.assert_error("missing local anchor")

    def test_optional_agent_guides_check_links_and_anchors(self):
        self.assert_valid()
        for name in ("SKILL.md", "llms.txt"):
            with self.subTest(name=name):
                guide = self.root / name
                guide.write_text("# Tools\n[Example](docs/example.md#english) [Top](#tools)\n", encoding="utf-8")
                self.assert_valid()
                self.change(name, "docs/example.md", "docs/missing.md")
                self.assert_error(f"{name}: broken local link")
                self.change(name, "docs/missing.md#english", "docs/example.md#absent")
                self.assert_error(f"{name}: missing local anchor: docs/example.md#absent")
                self.change(name, "#tools", "#absent")
                self.assert_error(f"{name}: missing local anchor: #absent")
                guide.unlink()

    def test_language_indexes_link_to_each_other(self):
        for name, other in (("README.md", "README.zh-CN.md"), ("README.zh-CN.md", "README.md")):
            with self.subTest(name=name):
                self.write_catalog()
                self.change(name, f'href="{other}"', f'href="{name}"')
                self.assert_error(f"must link to {other}")

    def test_obsolete_english_index_is_rejected(self):
        (self.root / "README.en.md").write_text("# Old index", encoding="utf-8")
        self.assert_error("README.en.md")

    def test_index_switch_accepts_markdown_links_but_not_images(self):
        self.change("README.md", '<a href="README.zh-CN.md">简体中文</a>', "[简体中文](README.zh-CN.md)")
        self.assert_valid()
        self.change("README.md", "[简体中文]", "![简体中文]")
        self.assert_error("must link to README.zh-CN.md")

    def test_featured_links_also_follow_the_index_language(self):
        self.change("README.md", "# Catalog", "# Catalog\n[Featured](docs/example.md#中文)")
        self.assert_error("entry link must target english")

    def test_index_anchors_match_the_index_language(self):
        for name, expected, wrong in (("README.md", "english", "中文"), ("README.zh-CN.md", "中文", "english")):
            with self.subTest(name=name):
                self.write_catalog()
                self.change(name, f"docs/example.md#{expected}", f"docs/example.md#{wrong}")
                self.assert_error(f"entry link must target {expected}")

    def test_counts_stars_and_status_drift(self):
        self.change("README.md", "included-1-blue", "included-2-blue")
        self.assert_error("badge count")
        self.change("README.md", "AI tools | 1000", "AI tools | 9")
        self.assert_error("index Stars")
        self.change("docs/example.md", "已收录 / Included", "候选 / Candidate")
        self.assert_error("status header")

    def test_duplicate_repository_and_stable_node_identity(self):
        other = copy.deepcopy(self.data)
        other["metadata"]["id"] = "other"
        self.write_catalog([self.data, other])
        self.assert_error("duplicate repo")
        other["metadata"]["repository"] = other["snapshot"]["full_name"] = "owner/other"
        self.write_catalog([self.data, other])
        self.assert_error("duplicate node_id")

    def test_evidence_fold_and_short_row(self):
        self.change("docs/example.md", "<details>", "")
        self.assert_error("details block")
        self.write_catalog()
        self.change("README.md", " | Example | AI tools | 1000 |", " |")
        self.assert_error("index row requires exactly four columns")

    def test_legacy_ledger_is_immutable(self):
        self.make_legacy()
        fixed = self.policy["legacy_admissions"][0]
        for records in ([], [dict(fixed, baseline_evaluated_at="2026-11-15T00:00:00Z")],
                        [fixed, dict(fixed, id="extra", repository="x/y", repo_node_id="R_x")]):
            with self.subTest(records=records):
                self.policy["legacy_admissions"] = records
                self.write_catalog()
                self.assert_error("fixed 275-record ledger")

    def test_legacy_rename_needs_stable_identifiers_and_new_evidence(self):
        original = copy.deepcopy(self.data)
        self.make_legacy()
        self.data["metadata"]["current_repository"] = "org/new"
        self.write_catalog()
        self.assert_valid()
        self.data["metadata"]["current_repository"] = "bad/repo/path"
        self.write_catalog()
        self.assert_error("current_repository must be owner/name")
        self.data = original
        meta = self.data["metadata"]
        meta["repository"] = self.data["snapshot"]["full_name"] = "org/new"
        meta["activity_evidence"][0]["url"] = "https://github.com/org/new/commit/" + "a" * 40
        self.write_catalog()
        self.assert_error("legacy admission identity mismatch")
        self.data["evaluated_at"] = "2026-11-17T01:00:00Z"
        self.write_catalog()
        self.assert_valid()
        self.data["snapshot"]["stargazers_count"] = 10
        self.write_catalog()
        self.assert_error("requires at least 1000 Stars")
        meta["repo_node_id"] = self.data["snapshot"]["repo_node_id"] = "R_different"
        self.write_catalog()
        self.assert_error("legacy admission identity mismatch")
        meta["id"] = "other"
        meta["repository"] = self.data["snapshot"]["full_name"] = "owner/example"
        self.write_catalog()
        self.assert_error("legacy admission identity mismatch")

    def test_configuration_json_outside_review_fold(self):
        path = "docs/example.md"
        sample = '\n```json\n{"sample": true}\n```\n'
        for heading in ("## 中文", "## English"):
            self.change(path, heading, heading + sample)
        self.change(path, "<details>", "<details open>")
        self.assert_valid()
        self.change(path, "</details>", sample + "</details>")
        self.assert_error("exactly one JSON evidence block")

    def test_current_repository_cannot_shadow_another_entry(self):
        other = self.second_entry()
        self.data["metadata"]["current_repository"] = "OWNER/Other"
        self.write_catalog([self.data, other])
        self.assert_error("duplicate current_repository")

    def test_alternatives_are_unique_known_ids(self):
        for value in ("example", [1], [""], [" "], ["example"], ["other"], ["other", "other"]):
            with self.subTest(value=value):
                self.data["metadata"]["alternatives"] = value
                self.write_catalog()
                self.assert_error("alternatives")

    def test_profile_types_and_ontology(self):
        valid = dict(subdomain="tools", interfaces=["cli"], capabilities=["read-text", "write-text"],
                     inputs=["text"], outputs=["text"], platforms=["linux"], constraints=[],
                     callable_entrypoint=None)
        ontology = dict(subdomains={"tools": "Tools"}, interfaces=["cli"], modalities=["text"],
                        platforms=["linux"], constraints=["requires-api-key"])
        directory = self.root / "knowledge-graph"
        directory.mkdir()
        (directory / "ontology.json").write_text(json.dumps(ontology), encoding="utf-8")
        meta = self.data["metadata"]
        meta["ai_profile"] = valid
        self.write_catalog()
        self.assert_valid()
        for field, value in (("subdomain", "missing"), ("interfaces", []), ("interfaces", ["api"]),
                             ("capabilities", [""]), ("capabilities", []), ("inputs", ["file"]),
                             ("outputs", [None]), ("platforms", ["other"]), ("constraints", ["invalid"]),
                             ("callable_entrypoint", 123)):
            with self.subTest(field=field):
                meta["ai_profile"] = {**valid, field: value}
                self.write_catalog()
                self.assert_error("ai_profile." + field)
        meta["ai_profile"] = []
        self.write_catalog()
        self.assert_error("ai_profile must be dict")

    def test_profile_keys_and_capability_contract(self):
        profile = dict(subdomain="tools", interfaces=["cli"], inputs=["text"], outputs=["text"],
                       platforms=["linux"], constraints=[], callable_entrypoint="tool --help")
        self.data["metadata"]["ai_profile"] = profile
        for count in (2, 8, 1, 9):
            with self.subTest(count=count):
                profile["capabilities"] = [f"tool-{i}" for i in range(count)]
                self.write_catalog()
                if count in (2, 8):
                    self.assert_valid()
                else:
                    self.assert_error("ai_profile.capabilities must contain 2..8 items")
        for slug in ("Title", "a_b", "a b", "-a", "a-", "a--b", "read\n"):
            with self.subTest(slug=slug):
                profile["capabilities"] = ["parse-3d", slug]
                self.write_catalog()
                self.assert_error("invalid capability slug")
        profile.update(capabilities=["parse-3d", "render"], entrypoint="typo")
        self.write_catalog()
        self.assert_error("ai_profile unexpected keys: ['entrypoint']")

    def test_index_metadata_is_safe_for_single_line_table_rows(self):
        meta = self.data["metadata"]
        for field in ("name", "name_zh", "summary.en", "summary.zh-CN"):
            summary = field.startswith("summary.")
            target = meta["summary"] if summary else meta
            key = field.split(".")[-1]
            for char in ("\r\n" if summary else "\r\n[]"):
                with self.subTest(field=field, char=char):
                    with patch.dict(target, {key: "left" + char + "right"}):
                        self.write_catalog()
                        self.assert_error(f"metadata.{field} must be a single line")

    def test_index_text_labels_and_totals(self):
        for readme, old, new, error in (
            ("README.md", "1 included projects", "7 included projects", "badge alt"),
            ("README.md", "Each of the 1 projects", "Each of the 9 projects", "browse project count"),
            ("README.zh-CN.md", "1 个项目按", "2 个项目按", "browse project count"),
            ("README.zh-CN.md", "1 categories", "8 categories", "badge alt"),
            ("README.md", "[AI tools](#included-ai)", "[AI 工具](#included-ai)", "navigation category label"),
            ("README.zh-CN.md", " | 示例 | AI 工具 |", " | 错误 | AI 工具 |", "index summary"),
            ("README.md", "| [Example]", "| [Wrong]", "index name"),
            ("README.md", " | AI tools | 1000", " | AI 工具 | 1000", "category label"),
            ("README.zh-CN.md", " | AI 工具 | 1000", " | AI tools | 1000", "category label"),
            ("README.md", " | 1000 |", " | 1000 | extra |", "exactly four columns"),
            ("README.md", CHECK.SEPARATOR, "| --- | --- |", "header or separator"),
            ("README.md", "\n\n</details>", "\n</details>", "blank line before"),
            ("README.md", "\n</details>", "\nstray text\n</details>", "continuous category table"),
        ):
            with self.subTest(readme=readme, old=old):
                self.write_catalog()
                self.change(readme, old, new)
                self.assert_error(error)

    def second_entry(self):
        other = copy.deepcopy(self.data)
        other["metadata"].update(id="other", name="Another", repository="owner/other", repo_node_id="R_2")
        other["snapshot"].update(full_name="owner/other", repo_node_id="R_2")
        other["metadata"]["activity_evidence"][0]["url"] = "https://github.com/owner/other/commit/" + "e" * 40
        return other

    def test_contiguous_tables_featured_and_order(self):
        self.write_catalog([self.data, self.second_entry()])
        self.assert_valid()
        path = "README.zh-CN.md"
        self.change(path, "| [Another]", "\n| [Another]")
        self.assert_error("continuous category table")
        self.change(path, "\n\n| [Another]", "\n| [Another]")
        self.change(path, "[Featured](docs/example", "[Featured](docs/other")
        self.assert_error("featured entries differ")
        rows = [line for line in (self.root / path).read_text(encoding="utf-8").splitlines()
                if line.startswith("| [") and "docs/" in line]
        self.change(path, "\n".join(rows), "\n".join(reversed(rows)))
        self.assert_error("category entry order differs")

    def test_sync_is_read_only_in_check_mode_and_write_is_idempotent(self):
        def sync(flag):
            return subprocess.run([sys.executable, "-B", REPO / "scripts/sync_readme.py",
                                   "--root", self.root, flag], capture_output=True, text=True)

        self.data["metadata"]["alternatives"] = ["other"]
        other = self.second_entry()
        other["metadata"].pop("alternatives")
        self.write_catalog([self.data, other])
        self.change("docs/example.md", '"name": "Example",', '"name": "Example", "name_zh": "示例名称",')
        self.change("docs/example.md", '"en": "Example"', '"en": "Text | JSON"')
        self.change("README.md", "Each of the 2", "Each of the 8")
        self.change("README.zh-CN.md", "2 included projects", "8 included projects")
        self.change("README.zh-CN.md", "| [Another]", "\n| [Another]")
        before = {p: p.read_bytes() for p in self.root.glob("README*")}
        self.assertEqual(1, sync("--check").returncode)
        self.assertEqual(before, {p: p.read_bytes() for p in before})
        result = sync("--write")
        self.assertEqual(0, result.returncode, result.stderr)
        self.assert_valid()
        for path in before:
            text = path.read_text(encoding="utf-8")
            self.assertLess(text.index("| [Another]"), text.index("| [示例名称]" if "zh-CN" in path.name else "| [Example]"))
            self.assertIn("[Featured](docs/example", text)
        self.assertEqual(0, sync("--check").returncode)
        self.assertEqual("", sync("--write").stdout)

    def test_sync_refuses_partial_writes_if_second_index_is_malformed(self):
        self.change("README.md", "1 included projects", "8 included projects")
        self.change("README.zh-CN.md", "</details>", "")
        before = {p: p.read_bytes() for p in self.root.glob("README*")}
        result = subprocess.run([sys.executable, "-B", REPO / "scripts/sync_readme.py",
                                 "--root", self.root, "--write"], capture_output=True)
        self.assertNotEqual(0, result.returncode)
        self.assertEqual(before, {p: p.read_bytes() for p in before})

    def test_navigation_counts_and_duplicate_rows(self):
        self.change("README.md", "| Models | [1](#included-ai) |", "| Models | [2](#included-ai) |")
        self.assert_error("navigation count")
        self.change("README.md", "| [Example](docs/example.md#english) | Example | AI tools | 1000 |",
                    "| [Example](docs/example.md#english) | Example | AI tools | 1000 |\n| [Example](docs/example.md#english) | Example | AI tools | 1000 |")
        self.assert_error("exactly once in category lists")


class RepositoryChecks(unittest.TestCase):
    def test_fixed_ledger_digest_is_independent_of_order(self):
        policy = json.loads((REPO / "catalog-policy.json").read_text(encoding="utf-8"))
        rows = [(r["id"], r["repository"], r["repo_node_id"], r["baseline_evaluated_at"])
                for r in policy["legacy_admissions"]]
        self.assertEqual(275, len(rows))
        self.assertEqual(CHECK.LEGACY_SHA256, CHECK.legacy_digest(reversed(rows)))
        self.assertNotEqual(CHECK.LEGACY_SHA256, CHECK.legacy_digest(rows[:-1]))

    def test_real_repository(self):
        self.assertEqual([], CHECK.check_catalog(REPO))


if __name__ == "__main__":
    unittest.main()
