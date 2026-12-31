#!/usr/bin/env python3
"""Read-only, offline checks for the Markdown catalog (Python standard library)."""

import argparse
import calendar
from collections import Counter
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import unquote, urlsplit


CATEGORIES = {
    "ai": ("AI 工具", "AI tools"),
    "development": ("开发辅助", "Development", "Development tools"),
    "media": ("图像与音视频", "Images, audio and video"),
    "productivity": ("文档与效率", "Documents and productivity", "Productivity"),
    "automation": ("自动化", "Automation"),
    "operations": ("部署与运维", "Deployment and operations", "Operations"),
    "data": ("数据处理", "Data processing"),
    "terminal": ("终端与 Shell", "Terminal and shell", "Terminal and Shell"),
    "knowledge": ("知识与学习", "Knowledge and learning"),
}
JSON_BLOCK = re.compile(r"^```json\s*\n(.*?)\n```", re.M | re.S)
LINK = re.compile(r'\]\(([^\s)]+)(?:\s+"[^"]*")?\)|(?:href|src)=[\'"]([^\'"]+)[\'"]')
INDEX_ANCHORS = {"README.md": "english", "README.zh-CN.md": "中文"}
POLICY = {
    "schema_version": 1,
    "policy_id": "ai-dictionary-2026-12-25",
    "activity_months": 3,
    "min_stars": 1000,
    "star_growth_months": 1,
    "min_star_growth": 500,
    "star_growth_days": 7,
    "min_weekly_star_growth": 200,
    "license_required": False,
    "ai_task_relevance_required": True,
}
ACTIVITY_TYPES = {"commit", "pr", "pull_request", "issue", "release"}
# This library can be reassessed with older, verifiable activity. Star
# approvals below are separate and apply only to a single assessment.
SFX_KIT_ACTIVITY_EXCEPTION = {
    "exception_id": "sfx-kit-activity-2026-12-31",
    "id": "sfx-kit",
    "repository": "wyzowl/sfx-kit",
    "repo_node_id": "R_kgDOVPt-AQ",
    "waived_criteria": ["activity_window"],
    "authorization": {
        "type": "explicit_user_request",
        "instruction": "收录进来吧，并且由于是一个专业库，不需要2个月更新的限制",
        "recorded_at": "2026-12-31T05:30:12Z",
    },
}
# Explicitly user-authorized reviews where only the Star threshold is waived.
# Policy JSON records each authorization; it cannot grant new exceptions or move
# an approval to another repository or assessment.
SCM_STAR_EXCEPTION = {
    "exception_id": "scm-star-2026-11-17",
    "id": "scm",
    "repository": "allenv0/SCM",
    "repo_node_id": "R_kgDOU6YAgA",
    "baseline_evaluated_at": "2026-11-17T15:22:59Z",
}
SCM_STAR_AUTHORIZATION = {
    "type": "explicit_user_request",
    "instruction": "正式收录SCM",
    "recorded_at": "2026-11-17T15:22:59Z",
}
CODE2VIDEO_NANO_STAR_EXCEPTION = {
    "exception_id": "code2video-nano-star-2026-12-23",
    "id": "code2video-nano",
    "repository": "nanolize/code2video-nano",
    "repo_node_id": "R_kgDOWY2c3g",
    "baseline_evaluated_at": "2026-12-23T14:56:45Z",
}
CODE2VIDEO_NANO_STAR_AUTHORIZATION = {
    "type": "explicit_user_request",
    "instruction": "豁免 Star 门槛单独收录 nanolize/code2video-nano，并将全部改动提交并推送到远端",
    "recorded_at": "2026-12-23T14:56:45Z",
}
AUTHORIZED_STAR_EXCEPTIONS = {
    SCM_STAR_EXCEPTION["exception_id"]: (SCM_STAR_EXCEPTION, SCM_STAR_AUTHORIZATION),
    CODE2VIDEO_NANO_STAR_EXCEPTION["exception_id"]: (
        CODE2VIDEO_NANO_STAR_EXCEPTION,
        CODE2VIDEO_NANO_STAR_AUTHORIZATION,
    ),
}


def months_before(value, months):
    year, month0 = divmod(value.year * 12 + value.month - 1 - months, 12)
    month = month0 + 1
    return value.replace(year=year, month=month,
                         day=min(value.day, calendar.monthrange(year, month)[1]))


def web_url(value):
    if not isinstance(value, str) or any(c.isspace() for c in value):
        return False
    try:
        parts = urlsplit(value)
        return parts.scheme in {"http", "https"} and bool(parts.hostname) and not parts.username
    except ValueError:
        return False


def event_url(value, repo, event_type):
    if not web_url(value) or not isinstance(repo, str):
        return False
    parts = urlsplit(value)
    if parts.scheme != "https":
        return False
    if parts.hostname == "github.com":
        prefix = "/" + repo + "/"
        endings = {"commit": r"commit/[0-9a-fA-F]{40}",
                   "pr": r"pull/[1-9][0-9]*", "pull_request": r"pull/[1-9][0-9]*",
                   "issue": r"issues/[1-9][0-9]*", "release": r"releases/(?:tag/[^?#]+|[1-9][0-9]*)"}
    elif parts.hostname == "api.github.com":
        prefix = "/repos/" + repo + "/"
        endings = {"commit": r"commits/[0-9a-fA-F]{40}",
                   "pr": r"pulls/[1-9][0-9]*", "pull_request": r"pulls/[1-9][0-9]*",
                   "issue": r"issues/[1-9][0-9]*", "release": r"releases/(?:tags/[^?#]+|[1-9][0-9]*)"}
    else:
        return False
    return (parts.path[:len(prefix)].lower() == prefix.lower()
            and re.fullmatch(endings.get(event_type, r"(?!)"), parts.path[len(prefix):]) is not None)


def artifact_url(value, repo):
    if not web_url(value) or not isinstance(repo, str):
        return False
    parts = urlsplit(value)
    prefix = "/" + repo + "/"
    if (parts.scheme != "https" or parts.netloc.lower() != "github.com"
            or not parts.path.lower().startswith(prefix.lower())):
        return False
    tail = parts.path[len(prefix):]
    if any(segment in ("", ".", "..") for segment in unquote(tail).split("/")):
        return False
    return re.fullmatch(r"blob/[0-9a-fA-F]{40}/.+|releases/(?:tag/[^?#]+|[1-9][0-9]*)", tail) is not None


def no_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key: " + key)
        result[key] = value
    return result


def anchors(text):
    text = re.sub(r"^```.*?^```\s*$", "", text, flags=re.M | re.S)
    result = set(re.findall(r'(?:id|name)=[\'"]([^\'"]+)', text))
    counts = Counter()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*#*\s*$", text, re.M):
        heading = re.sub(r"<[^>]+>", "", heading).lower()
        slug = "".join(c for c in heading if c in "_- " or unicodedata.category(c)[0] not in "PSZC").replace(" ", "-")
        number = counts[slug]
        counts[slug] += 1
        result.add(slug + ("-" + str(number) if number else ""))
    return result


# Immutable 2026-11-17 ledger, including entries later removed from the index.
LEGACY_SHA256 = "4f67e78aa9b41aa9904639fe90db6d0d915346f713befe478dc13109d3f7f00c"
TABLE_HEADERS = {
    "en": "| Project | Purpose | Category | Stars |",
    "zh-CN": "| 项目 | 用途 | 分类 | Star |",
}
SEPARATOR = "| --- | --- | --- | ---: |"
BROWSE_TOTAL = {"en": r"Each of the (\d+) projects", "zh-CN": r"(\d+) 个项目按主要用途"}
CATEGORY_BLOCK = re.compile(
    r"""^<a id=["']included-([\w-]+)["']></a>\s*<details(?:\s[^>]*)?>(.*?)^</details>[ \t]*$""",
    re.M | re.S,
)


def legacy_digest(rows):
    encoded = json.dumps(sorted(rows), ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def read_evidence(text):
    """Only the review fold is data. Other sections can include JSON examples."""
    sections = re.findall(r"^## Review evidence[ \t]*\n(.*?)(?=^#{1,2} |\Z)", text, re.M | re.S)
    if len(sections) != 1:
        raise ValueError("expected exactly one review-evidence heading")
    folds = re.findall(r"<details(?:\s[^>]*)?>(.*?)</details>", sections[0], re.S)
    blocks = [block for fold in folds for block in JSON_BLOCK.findall(fold)]
    if len(blocks) != 1:
        raise ValueError("expected exactly one JSON evidence block inside a details block")
    data = json.loads(blocks[0], object_pairs_hook=no_duplicate_keys)
    if not isinstance(data, dict):
        raise ValueError("JSON evidence must be an object")
    return data


def category_label(key, lang):
    return CATEGORIES[key][0 if lang == "zh-CN" else 1]


def cell(value):
    return value.replace("|", r"\|")


def validate_profile(profile, ontology, path, error):
    if not isinstance(profile, dict):
        error(path, "ai_profile must be dict")
        return
    facets = {"interfaces": "interfaces", "capabilities": None, "inputs": "modalities",
              "outputs": "modalities", "platforms": "platforms", "constraints": "constraints"}
    extra = sorted(set(profile) - {"subdomain", "callable_entrypoint", *facets})
    if extra:
        error(path, f"ai_profile unexpected keys: {extra}")

    def valid(key, value, vocab):
        if not isinstance(value, str) or not value.strip():
            error(path, f"ai_profile.{key} requires nonempty strings")
        elif ontology is not None and vocab and value not in ontology.get(vocab, ()):
            error(path, f"ai_profile.{key} unknown value: {value}")

    valid("subdomain", profile.get("subdomain"), "subdomains")
    for key, vocab in facets.items():
        values = profile.get(key)
        if not isinstance(values, list) or (not values and key != "constraints"):
            kind = "a list" if key == "constraints" else "a nonempty list"
            error(path, f"ai_profile.{key} must be {kind}")
            continue
        if all(isinstance(item, str) for item in values) and len(values) != len(set(values)):
            error(path, f"ai_profile.{key} contains duplicates")
        if key == "capabilities" and not 2 <= len(values) <= 8:
            error(path, "ai_profile.capabilities must contain 2..8 items")
        for value in values:
            valid(key, value, vocab)
            if key == "capabilities" and isinstance(value, str) and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value):
                error(path, f"ai_profile.capabilities invalid capability slug: {value!r}")
    if "callable_entrypoint" not in profile or profile["callable_entrypoint"] is not None:
        valid("callable_entrypoint", profile.get("callable_entrypoint"), None)


def check_tables(text, entries, counts, readme, lang, error):
    order = {}
    seen = Counter()
    for match in CATEGORY_BLOCK.finditer(text):
        key, body = match.groups()
        if key not in counts or key in order:
            error(readme, f"unexpected or repeated category: {key}")
            continue
        order[key] = []
        label = category_label(key, lang)
        unit = "项" if lang == "zh-CN" else "projects"
        if not body.endswith("\n\n") or body.endswith("\n\n\n"):
            error(readme, f"{key}: expected one blank line before </details>")
        lines = body.strip("\n").splitlines()
        summary = f"<summary><strong>{label}</strong> · {counts[key]} {unit}</summary>"
        if not lines or lines[0] != summary:
            error(readme, f"{key}: category summary count or label differs from entries")
        if lines[1:4] != ["", TABLE_HEADERS[lang], SEPARATOR]:
            error(readme, f"{key}: invalid category table header or separator")
        for line in lines[4:]:
            if not line.startswith("| ") or not line.endswith(" |"):
                error(readme, f"{key}: expected a continuous category table without blank lines")
                continue
            columns = [c.strip() for c in re.split(r"(?<!\\)\|", line[1:-1])]
            if len(columns) != 4:
                error(readme, f"{key}: index row requires exactly four columns")
                continue
            link, purpose, category, stars = columns
            target = re.fullmatch(r"\[(.*?)\]\((docs/[^)#]+)#([^)]+)\)", link)
            if not target or target[2] not in entries:
                error(readme, f"{key}: invalid or unknown entry {link}")
                continue
            name, path, anchor = target.groups()
            order[key].append(path)
            seen[path] += 1
            entry = entries[path]
            if anchor != INDEX_ANCHORS[readme]:
                error(readme, f"entry link must target {INDEX_ANCHORS[readme]}: {path}")
            if key != entry["category"] or category != label:
                error(readme, f"index category label differs for {path}")
            if stars != str(entry["stars"]):
                error(readme, f"index Stars differ for {path}")
            if name != cell(entry["names"][lang]):
                error(readme, f"index name differs for {path}")
            if purpose != cell(str(entry["summary"].get(lang, ""))):
                error(readme, f"index summary differs for {path}")
    if set(order) != set(counts):
        error(readme, "expected a details table for each category")
    for path in entries:
        if seen[path] != 1:
            error(readme, f"entry must appear exactly once in category lists: {path} (found {seen[path]})")
    return order


def check_catalog(root, now=None):
    root = Path(root).resolve()
    now = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    errors, entries, texts = [], {}, {}

    def error(path, message):
        errors.append(f"{path}: {message}")

    def required(obj, key, kind, path):
        value = obj.get(key) if isinstance(obj, dict) else None
        if not isinstance(value, kind) or (kind is int and isinstance(value, bool)):
            error(path, f"{key} must be {kind.__name__}")
            return {} if kind is dict else [] if kind is list else None
        if kind is str and not value.strip():
            error(path, f"{key} must not be empty")
        return value

    def timestamp(value, field, path):
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
            if parsed.tzinfo is None:
                raise ValueError("timezone required")
            parsed = parsed.astimezone(timezone.utc)
        except (AttributeError, TypeError, ValueError, OverflowError):
            error(path, f"{field} must be an ISO timestamp with a timezone")
            return None
        if parsed > now:
            error(path, f"{field} must not be in the future")
        return parsed

    def source(obj, key, path):
        value = required(obj, key, str, path)
        if not web_url(value):
            error(path, f"{key} must be an HTTP(S) source URL")
        return value

    def bilingual(obj, path):
        for language in ("zh-CN", "en"):
            required(obj, language, str, path)

    policy_path = "catalog-policy.json"
    try:
        policy = json.loads((root / policy_path).read_text(encoding="utf-8"), object_pairs_hook=no_duplicate_keys)
    except (OSError, ValueError) as exc:
        error(policy_path, f"cannot read policy: {exc}")
        policy = {}
    for key, expected in POLICY.items():
        value = policy.get(key) if isinstance(policy, dict) else None
        if type(value) is not type(expected) or value != expected:
            error(policy_path, f"{key} must equal {expected!r} for this policy")
    legacy_records = required(policy, "legacy_admissions", list, policy_path)
    legacy = {}
    historical = {}
    ledger = []
    legacy_keys = [set(), set(), set()]
    for record in legacy_records:
        fields = tuple(required(record, k, str, policy_path) for k in ("id", "repository", "repo_node_id"))
        baseline = timestamp(required(record, "baseline_evaluated_at", str, policy_path),
                             "legacy baseline_evaluated_at", policy_path)
        if not all(fields):
            continue
        if not re.fullmatch(r"[^/\s]+/[^/\s]+", fields[1]):
            error(policy_path, "legacy repository must be owner/name")
        keys = (fields[0].lower(), fields[1].lower(), fields[2])
        for key_set, key in zip(legacy_keys, keys):
            if key in key_set:
                error(policy_path, "duplicate legacy identity: " + key)
            key_set.add(key)
        legacy[fields] = baseline
        historical[fields[0], fields[2]] = (baseline, fields[1].lower())
        ledger.append((*fields, record.get("baseline_evaluated_at") if baseline else ""))
    if legacy_digest(ledger) != LEGACY_SHA256:
        error(policy_path, "legacy_admissions differ from the fixed 275-record ledger")

    window_records = policy.get("activity_window_exceptions", []) if isinstance(policy, dict) else []
    window_exceptions = {}
    if window_records == [SFX_KIT_ACTIVITY_EXCEPTION]:
        record = window_records[0]
        key = (record["id"], record["repository"], record["repo_node_id"])
        approved_at = timestamp(record["authorization"]["recorded_at"],
                                "activity authorization.recorded_at", policy_path)
        window_exceptions[key] = (record["exception_id"], approved_at)
    elif window_records != []:
        error(policy_path, "unauthorized activity_window_exceptions")

    explicit_records = policy.get("explicit_admissions", []) if isinstance(policy, dict) else []
    if not isinstance(explicit_records, list):
        error(policy_path, "explicit_admissions must be list")
        explicit_records = []
    explicit, explicit_ids = {}, set()
    for record in explicit_records:
        start_errors = len(errors)
        fields = {key: required(record, key, str, policy_path) for key in SCM_STAR_EXCEPTION}
        authorized = AUTHORIZED_STAR_EXCEPTIONS.get(fields["exception_id"])
        if authorized is None:
            if fields["exception_id"]:
                error(policy_path, "explicit admission exception_id is not authorized")
        else:
            expected_fields, expected_authorization = authorized
            for key, expected in expected_fields.items():
                if fields[key] != expected:
                    error(policy_path, f"explicit admission {key} is not authorized")
        baseline = timestamp(fields["baseline_evaluated_at"], "explicit baseline_evaluated_at", policy_path)
        waived = required(record, "waived_criteria", list, policy_path)
        if waived != ["star_threshold"]:
            error(policy_path, "explicit admission may waive only star_threshold")
        authorization = required(record, "authorization", dict, policy_path)
        for key in SCM_STAR_AUTHORIZATION:
            value = required(authorization, key, str, policy_path)
            if authorized is not None and value != authorized[1][key]:
                error(policy_path, f"explicit authorization {key} is not authorized")
        timestamp(authorization.get("recorded_at"), "explicit authorization.recorded_at", policy_path)
        bilingual(required(record, "reason", dict, policy_path), policy_path)
        exception_id = fields["exception_id"]
        if exception_id in explicit_ids:
            error(policy_path, "duplicate explicit admission: " + str(exception_id))
        explicit_ids.add(exception_id)
        if authorized is not None and len(errors) == start_errors:
            explicit[exception_id] = (tuple(fields[key] for key in ("id", "repository", "repo_node_id")), baseline)

    def growth_evidence(metadata, snapshot_at, stars, evaluated_at, path):
        start_errors = len(errors)
        growth = required(metadata, "star_growth_evidence", dict, path)
        window = growth.get("window", "1m")
        if window not in ("1m", "7d"):
            error(path, "star_growth_evidence.window must be 1m or 7d")
            return False
        start_at = timestamp(required(growth, "start_at", str, path), "star_growth_evidence.start_at", path)
        end_at = timestamp(required(growth, "end_at", str, path), "star_growth_evidence.end_at", path)
        start_stars = required(growth, "start_stars", int, path)
        end_stars = required(growth, "end_stars", int, path)
        source(growth, "source_url", path)
        source(growth, "baseline_source_url", path)
        if any(value is not None and value < 0 for value in (start_stars, end_stars)):
            error(path, "star growth counts must not be negative")
        if end_at and snapshot_at and end_at != snapshot_at:
            error(path, "star growth end_at must match snapshot.last_success_at")
        if end_at and evaluated_at and end_at > evaluated_at:
            error(path, "star growth end_at must not follow evaluation")
        if end_at and evaluated_at and end_at.date() != evaluated_at.date():
            error(path, "star growth end_at must be on the evaluation's UTC date")
        if end_stars is not None and end_stars != stars:
            error(path, "star growth end_stars must match snapshot Stars")
        if window == "7d":
            minimum = POLICY["min_weekly_star_growth"]
            if start_at and end_at and end_at - start_at != timedelta(days=POLICY["star_growth_days"]):
                error(path, "star growth start_at must be exactly seven days before end_at")
            if required(growth, "repo_node_id", str, path) != metadata.get("repo_node_id"):
                error(path, "weekly growth repo_node_id must match the entry")
            if not artifact_url(required(growth, "artifact_url", str, path), metadata.get("repository")):
                error(path, "artifact_url must identify a pinned file or release in this repository")
            required(growth, "entrypoint", str, path)
            bilingual(required(growth, "reusable_artifact", dict, path), path)
        else:
            minimum = POLICY["min_star_growth"]
            if start_at and end_at:
                try:
                    expected_start = months_before(end_at, POLICY["star_growth_months"])
                except ValueError:
                    expected_start = None
                if start_at != expected_start:
                    error(path, "star growth start_at must be exactly one calendar month before end_at")
        if start_stars is not None and end_stars is not None and end_stars - start_stars < minimum:
            error(path, f"star growth must be at least {minimum} net Stars")
        return len(errors) == start_errors

    ontology = None
    vocabulary = root / "knowledge-graph/ontology.json"
    if vocabulary.exists():
        try:
            ontology = json.loads(vocabulary.read_text(encoding="utf-8"), object_pairs_hook=no_duplicate_keys)
            if not isinstance(ontology, dict) or any(
                not isinstance(ontology.get(key), (list, dict))
                for key in ("subdomains", "interfaces", "modalities", "platforms", "constraints")
            ):
                raise ValueError("invalid ontology vocabulary")
        except (OSError, ValueError) as exc:
            error(vocabulary, str(exc))
            ontology = None

    docs = sorted((root / "docs").glob("*.md"))
    if not docs:
        error("docs", "no entries found")
    for file in docs:
        path = file.relative_to(root).as_posix()
        text = file.read_text(encoding="utf-8")
        texts[path] = text
        try:
            data = read_evidence(text)
        except ValueError as exc:
            error(path, f"invalid JSON: {exc}")
            continue
        before = text.split("## Review evidence", 1)[0]
        if not {"中文", "english"} <= anchors(before):
            error(path, "entry requires Chinese and English sections")
        evaluated_at = timestamp(required(data, "evaluated_at", str, path), "evaluated_at", path)
        eligibility = required(data, "eligibility", dict, path)
        metadata = required(data, "metadata", dict, path)
        snapshot = required(data, "snapshot", dict, path)
        status = required(eligibility, "status", str, path)
        reasons = required(eligibility, "reasons", list, path)
        if status != "eligible":
            error(path, "all catalog entries must have eligible status; candidates are not supported")
        if reasons:
            error(path, "eligible entry must have no blocking reasons")
        if any(not isinstance(reason, str) for reason in reasons):
            error(path, "eligibility reasons must be strings")
        entry_id = required(metadata, "id", str, path)
        repo = required(metadata, "repository", str, path)
        node_id = required(metadata, "repo_node_id", str, path)
        category = required(metadata, "category", str, path)
        name = required(metadata, "name", str, path) or ""
        name_zh = required(metadata, "name_zh", str, path) if "name_zh" in metadata else name
        summary = required(metadata, "summary", dict, path)
        bilingual(summary, path)
        for field in ("name", "name_zh"):
            value = metadata.get(field)
            if isinstance(value, str) and any(c in value for c in "\r\n[]"):
                error(path, f"metadata.{field} must be a single line without square brackets")
        for lang in ("en", "zh-CN"):
            value = summary.get(lang)
            if isinstance(value, str) and re.search(r"[\r\n]", value):
                error(path, f"metadata.summary.{lang} must be a single line")
        if ontology is not None or "ai_profile" in metadata:
            validate_profile(metadata.get("ai_profile"), ontology, path, error)
        alternatives = required(metadata, "alternatives", list, path) if "alternatives" in metadata else []
        if any(not isinstance(v, str) or not v.strip() for v in alternatives):
            error(path, "alternatives must contain nonempty strings")
        elif entry_id in alternatives or len(set(alternatives)) != len(alternatives):
            error(path, "alternatives must not contain duplicates or self references")
        current = repo
        if "current_repository" in metadata:
            current = required(metadata, "current_repository", str, path)
            if not re.fullmatch(r"[^/\s]+/[^/\s]+", current or ""):
                error(path, "current_repository must be owner/name")
        if entry_id != file.stem:
            error(path, "metadata.id must match filename")
        if category not in CATEGORIES:
            error(path, "unknown category")
        if not isinstance(repo, str) or not re.fullmatch(r"[^/\s]+/[^/\s]+", repo):
            error(path, "repository must be owner/name")
        identity = (entry_id, repo, node_id)
        legacy_identity = identity in legacy
        is_legacy = legacy_identity and evaluated_at is not None and evaluated_at == legacy[identity]
        identity_keys = ((entry_id or "").lower(), (repo or "").lower(), node_id)
        # A transfer can change the name only on a fresh assessment. Both stable
        # identifiers must match, and another historical name stays reserved.
        baseline, old_name = historical.get((entry_id, node_id), (None, None))
        renamed = (baseline is not None and evaluated_at is not None and evaluated_at != baseline
                   and (identity_keys[1] == old_name or identity_keys[1] not in legacy_keys[1]))
        if not legacy_identity and not renamed and any(key in keys for key, keys in zip(identity_keys, legacy_keys)):
            error(path, "legacy admission identity mismatch: id, repository and repo_node_id must all match")
        if current and current.lower() in legacy_keys[1] and current.lower() != old_name:
            error(path, "legacy admission identity mismatch: repository reserved for a different entry")
        waive_window = False
        if "activity_window_exception" in eligibility:
            approval_id, approved_at = window_exceptions.get(identity, (None, None))
            waive_window = (current == repo and eligibility["activity_window_exception"] == approval_id
                            and approved_at is not None and evaluated_at is not None and evaluated_at >= approved_at)
            if not waive_window:
                error(path, "activity window exception is not authorized for this identity and review")
        star_exception = False
        if eligibility.get("admission_basis") == "user_directed_exception" or "exception_id" in eligibility:
            if eligibility.get("admission_basis") != "user_directed_exception":
                error(path, "exception_id requires user_directed_exception admission_basis")
            exception_id = required(eligibility, "exception_id", str, path)
            approval = explicit.get(exception_id)
            if approval is None:
                error(path, "explicit admission is not registered with valid authorization")
            elif identity != approval[0]:
                error(path, "explicit admission identity mismatch: id, repository and repo_node_id must all match")
            elif evaluated_at is None or evaluated_at != approval[1]:
                error(path, "explicit admission applies only to its authorized evaluation time")
            elif eligibility.get("admission_basis") == "user_directed_exception":
                star_exception = True
        stars = required(snapshot, "stargazers_count", int, path)
        if stars is not None and stars < 0:
            error(path, "Stars must not be negative")
        if snapshot.get("full_name") != repo or snapshot.get("repo_node_id") != node_id:
            error(path, "snapshot identity differs from metadata")
        for key in ("archived", "disabled"):
            required(snapshot, key, bool, path)
        required(snapshot, "visibility", str, path)
        snapshot_at = timestamp(required(snapshot, "last_success_at", str, path), "snapshot.last_success_at", path)
        # Both growth routes bind their end snapshot to the evaluation's UTC date.
        if evaluated_at and snapshot_at and snapshot_at > evaluated_at:
            error(path, "snapshot must not be later than evaluation")

        # Historical admissions preserve an exact identity at its original review
        # time. Changing that review time requires the current admission policy.
        if not is_legacy or "ai_task_relevance" in metadata:
            relevance = required(metadata, "ai_task_relevance", dict, path)
            supports = required(relevance, "supports_ai_tasks", bool, path)
            bilingual(required(relevance, "reason", dict, path), path)
            source(relevance, "source_url", path)
            if not is_legacy and supports is not True:
                error(path, "new entry must explicitly support AI tasks")
        needs_growth = not is_legacy and not star_exception and stars is not None and stars < POLICY["min_stars"]
        if needs_growth or "star_growth_evidence" in metadata:
            growth_ok = growth_evidence(metadata, snapshot_at, stars, evaluated_at, path)
            if needs_growth and not growth_ok:
                error(path, "new entry requires at least 1000 Stars or qualifying monthly growth (500) or weekly growth (200)")

        activities = required(metadata, "activity_evidence", list, path) if not is_legacy or "activity_evidence" in metadata else []
        qualifying = 0
        for activity in activities:
            if not isinstance(activity, dict):
                error(path, "activity evidence must be an object")
                continue
            if "qualifies" in activity:
                required(activity, "qualifies", bool, path)
            if is_legacy:
                # Check declared field types, but do not retroactively require new
                # evidence, dates within the new window, or a qualifying event.
                for key in ("type", "url", "occurred_at", "reviewed_at"):
                    if key in activity:
                        required(activity, key, str, path)
                if "reason" in activity:
                    bilingual(required(activity, "reason", dict, path), path)
                continue
            event_type = required(activity, "type", str, path)
            event_type = (event_type or "").lower()
            if event_type not in ACTIVITY_TYPES:
                error(path, "activity type must be commit, PR, issue or release")
            url = required(activity, "url", str, path)
            if not event_url(url, repo, event_type):
                error(path, "activity URL must identify the matching repository event")
            occurred_at = timestamp(required(activity, "occurred_at", str, path), "activity.occurred_at", path)
            if "reviewed_at" in activity:
                reviewed_at = timestamp(required(activity, "reviewed_at", str, path), "activity.reviewed_at", path)
                if occurred_at and reviewed_at and occurred_at > reviewed_at:
                    error(path, "activity cannot occur after its review")
            bilingual(required(activity, "reason", dict, path), path)
            in_window = False
            if occurred_at and evaluated_at:
                try:
                    cutoff = months_before(evaluated_at, POLICY["activity_months"]).date()
                    in_window = occurred_at <= evaluated_at and (waive_window or cutoff <= occurred_at.date())
                except ValueError:
                    pass
                if waive_window and occurred_at > evaluated_at:
                    error(path, "activity cannot occur after its evaluation")
                elif not in_window:
                    error(path, "activity must be within the three-calendar-month evaluation window")
            if in_window and activity.get("qualifies", True) is not False:
                qualifying += 1
        if not is_legacy and not qualifying:
            error(path, "activity evidence is still required" if waive_window
                  else "new entry requires recent activity evidence")

        headers = dict(re.findall(r"^\| ([^|\n]+) \| ([^|\n]*) \|$", before, re.M))
        if headers.get("Star") != str(stars):
            error(path, "Star header differs from snapshot")
        if headers.get("状态 / Status") != "已收录 / Included":
            error(path, "status header must be 已收录 / Included")
        labels = headers.get("分类 / Category", "").split(" / ")
        if category in CATEGORIES and (not labels or any(label not in CATEGORIES[category] for label in labels)):
            error(path, "category header differs from metadata")
        if headers.get("评估时间 / Evaluated at") != data.get("evaluated_at"):
            error(path, "evaluation header differs from evidence")
        entries[path] = {"id": entry_id, "repo": repo, "node_id": node_id,
                         "category": category, "stars": stars, "current_repository": current,
                         "names": {"en": name, "zh-CN": name_zh or ""}, "summary": summary,
                         "alternatives": alternatives}

    ids = {entry["id"] for entry in entries.values()}
    for path, entry in entries.items():
        for target in entry["alternatives"]:
            if isinstance(target, str) and target not in ids:
                error(path, f"alternatives references unknown id: {target}")

    for field in ("id", "repo", "node_id", "current_repository"):
        counts = Counter((str(e[field]).lower() if field != "node_id" else str(e[field])) for e in entries.values())
        for value, count in counts.items():
            if count > 1:
                error("docs", f"duplicate {field}: {value}")

    expected_counts = Counter(e["category"] for e in entries.values())
    if (root / "README.en.md").exists():
        error("README.en.md", "obsolete English index: use README.md")
    orders, featured = {}, {}
    for readme in INDEX_ANCHORS:
        file = root / readme
        if not file.is_file():
            error(readme, "missing catalog index")
            continue
        text = file.read_text(encoding="utf-8")
        texts[readme] = text
        if re.search(r'^##\s+(?:候选|Candidates)(?:\s|[（(]|$)|/badge/candidates-|(?:id|href)=[\'"]#?candidates?(?:-|[\'"])', text, re.M | re.I):
            error(readme, "candidate sections, anchors and badges are not supported")
        lang = "en" if readme == "README.md" else "zh-CN"
        orders[readme] = check_tables(text, entries, expected_counts, readme, lang, error)
        section = re.search(r"""<a id=["']featured["']></a>(.*?)(?=<a id=|\Z)""", text, re.S)
        featured[readme] = re.findall(r"\]\(docs/([^#)]+)\.md#", section[1]) if section else []
        if not featured[readme] or any(key not in ids for key in featured[readme]):
            error(readme, "missing or invalid featured entries")
        if re.findall(BROWSE_TOTAL[lang], text) != [str(len(entries))]:
            error(readme, "browse project count differs from entries")
        nav_seen = Counter()
        for line_no, line in enumerate(text.splitlines(), 1):
            nav = re.match(r"\| \[(.*?)\]\(#included-([^)]+)\) \|", line)
            if nav:
                label, category = nav.groups()
                if category in CATEGORIES and label != category_label(category, lang):
                    error(readme, f"line {line_no}: navigation category label differs for {category}")
                nav_seen[category] += 1
                columns = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(columns) != 3:
                    error(readme, f"line {line_no}: category navigation must have three columns")
                else:
                    number = re.fullmatch(r"(?:\[(\d+)\]\(#included-" + re.escape(category) + r"\)|(\d+))", columns[2])
                    if not number or int(number[1] or number[2]) != expected_counts[category]:
                        error(readme, f"line {line_no}: navigation count differs from entries")
                if category not in expected_counts:
                    error(readme, f"line {line_no}: unknown navigation category {category}")
        for category in expected_counts:
            if nav_seen[category] != 1:
                error(readme, f"navigation must contain category exactly once: {category}")
        totals = re.findall(
            r"(?:现有\s*|The catalog contains\s+)(\d+)(?:\s*个(?:已收录)?项目| (?:included )?projects)",
            text.replace("**", ""),
        )
        if not totals or any(int(n) != len(entries) for n in totals):
            error(readme, "intro project count differs from entries")
        for badge, expected in (("included", len(entries)), ("categories", len(expected_counts))):
            suffix = "included projects" if badge == "included" else "categories"
            if re.findall(r"""alt=["'](\d+) """ + suffix + r"""["']""", text) != [str(expected)]:
                error(readme, f"{badge} badge alt count differs from entries")
            values = re.findall(r"/badge/" + badge + r"-(\d+)-", text)
            if not values or any(int(v) != expected for v in values):
                error(readme, f"{badge} badge count differs from entries")
        values = re.findall(r"^## (?:已收录|Included)\s*[（(](\d+)[）)]", text, re.M)
        if len(values) != 1 or int(values[0]) != len(entries):
            error(readme, "included heading count differs from entries")

    if len(orders) == 2 and orders["README.md"] != orders["README.zh-CN.md"]:
        error("README", "category entry order differs between languages")
    if len(featured) == 2 and featured["README.md"] != featured["README.zh-CN.md"]:
        error("README", "featured entries differ between languages")

    for name in ("SKILL.md", "llms.txt"):
        if (root / name).is_file():
            texts[name] = (root / name).read_text(encoding="utf-8")

    for path, text in texts.items():
        prose = re.sub(r"^```.*?^```\s*$", "", text, flags=re.M | re.S)
        missing_indexes = INDEX_ANCHORS.keys() - {path} if path in INDEX_ANCHORS else set()
        for match in LINK.finditer(prose):
            url = match[1] or match[2]
            try:
                parts = urlsplit(url)
            except ValueError:
                error(path, "invalid link: " + url)
                continue
            if parts.scheme or parts.netloc:
                continue
            target = ((root / path).parent / unquote(parts.path)).resolve() if parts.path else root / path
            if not target.is_relative_to(root):
                error(path, "local link escapes repository: " + url)
                continue
            relative = target.relative_to(root).as_posix()
            if path in INDEX_ANCHORS:
                if relative in missing_indexes:
                    is_link = match[0].startswith("href=") or (
                        match[1] and re.search(r"(?<!!)\[[^\[\]\n]*$", prose[:match.start()])
                    )
                    if is_link:
                        missing_indexes.remove(relative)
                if relative in entries and unquote(parts.fragment) != INDEX_ANCHORS[path]:
                    error(path, f"entry link must target {INDEX_ANCHORS[path]}: {url}")
            if not target.exists():
                error(path, "broken local link: " + url)
            elif parts.fragment and target.is_file() and (target.suffix == ".md" or relative == "llms.txt"):
                target_text = texts.get(relative)
                if target_text is None:
                    target_text = target.read_text(encoding="utf-8")
                if unquote(parts.fragment) not in anchors(target_text):
                    error(path, "missing local anchor: " + url)
        for other in missing_indexes:
            error(path, f"index must link to {other}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = check_catalog(args.root)
    for message in errors:
        print(message, file=sys.stderr)
    print(f"Catalog check: {'FAIL' if errors else 'PASS'} ({len(errors)} errors)")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
