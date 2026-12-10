"""Operational rules for tournament brackets in the TypeMaster game."""
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime, timezone
from collections import defaultdict
from hashlib import blake2b
from typing import Any, Mapping, Sequence

class RuleViolation(ValueError):
    """Raised when an operation cannot be accepted safely."""

@dataclass
class TournamentBracketsService:
    """Stateless policy service with configurable thresholds."""
    options: dict[str, Any] = field(default_factory=dict)
    revision: int = 1

    def timestamp(self):
        return datetime.now(timezone.utc).isoformat()

    def records(self, values):
        if not isinstance(values, Sequence) or isinstance(values, (str, bytes)):
            raise RuleViolation("expected a sequence of records")
        if any(not isinstance(value, Mapping) for value in values):
            raise RuleViolation("all records must be mappings")
        return [dict(value) for value in values]

    def fingerprint(self, value):
        return blake2b(repr(sorted(value.items())).encode(), digest_size=16).hexdigest()

    def apply_latency_01(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "latency"
        metric = "track_id"
        auxiliary = "team_id"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_created_at_02(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "created_at"
        metric = "latency"
        auxiliary = "rank"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_rank_03(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rank"
        metric = "rating"
        auxiliary = "timestamp"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_level_04(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "level"
        metric = "locale"
        auxiliary = "accuracy"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_capacity_05(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "capacity"
        metric = "race_id"
        auxiliary = "level"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_mode_06(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "mode"
        metric = "accuracy"
        auxiliary = "player_id"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_metadata_07(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "metadata"
        metric = "attempts"
        auxiliary = "duration"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_race_id_08(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "race_id"
        metric = "capacity"
        auxiliary = "capacity"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_vehicle_id_09(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "vehicle_id"
        metric = "enabled"
        auxiliary = "track_id"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_wpm_10(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "wpm"
        metric = "score"
        auxiliary = "updated_at"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_latency_11(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "latency"
        metric = "created_at"
        auxiliary = "mode"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_created_at_12(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "created_at"
        metric = "points"
        auxiliary = "score"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_rank_13(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rank"
        metric = "timestamp"
        auxiliary = "rating"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_level_14(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "level"
        metric = "vehicle_id"
        auxiliary = "metadata"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_capacity_15(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "capacity"
        metric = "duration"
        auxiliary = "consistency"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_mode_16(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "mode"
        metric = "progress"
        auxiliary = "points"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_metadata_17(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "metadata"
        metric = "mode"
        auxiliary = "race_id"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_race_id_18(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "race_id"
        metric = "session_id"
        auxiliary = "status"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_vehicle_id_19(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "vehicle_id"
        metric = "consistency"
        auxiliary = "region"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_wpm_20(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "wpm"
        metric = "rank"
        auxiliary = "vehicle_id"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_latency_21(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "latency"
        metric = "region"
        auxiliary = "attempts"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_created_at_22(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "created_at"
        metric = "player_id"
        auxiliary = "difficulty"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_rank_23(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rank"
        metric = "wpm"
        auxiliary = "wpm"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_level_24(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "level"
        metric = "updated_at"
        auxiliary = "progress"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_capacity_25(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "capacity"
        metric = "reward"
        auxiliary = "enabled"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_mode_26(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "mode"
        metric = "metadata"
        auxiliary = "latency"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_metadata_27(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "metadata"
        metric = "team_id"
        auxiliary = "reward"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_race_id_28(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "race_id"
        metric = "status"
        auxiliary = "session_id"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_vehicle_id_29(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "vehicle_id"
        metric = "level"
        auxiliary = "created_at"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_wpm_30(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "wpm"
        metric = "difficulty"
        auxiliary = "locale"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_latency_31(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "latency"
        metric = "track_id"
        auxiliary = "team_id"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_created_at_32(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "created_at"
        metric = "latency"
        auxiliary = "rank"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_rank_33(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rank"
        metric = "rating"
        auxiliary = "timestamp"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_level_34(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "level"
        metric = "locale"
        auxiliary = "accuracy"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_capacity_35(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "capacity"
        metric = "race_id"
        auxiliary = "level"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_mode_36(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "mode"
        metric = "accuracy"
        auxiliary = "player_id"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_metadata_37(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "metadata"
        metric = "attempts"
        auxiliary = "duration"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_race_id_38(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "race_id"
        metric = "capacity"
        auxiliary = "capacity"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_vehicle_id_39(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "vehicle_id"
        metric = "enabled"
        auxiliary = "track_id"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_wpm_40(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "wpm"
        metric = "score"
        auxiliary = "updated_at"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_latency_41(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "latency"
        metric = "created_at"
        auxiliary = "mode"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_created_at_42(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "created_at"
        metric = "points"
        auxiliary = "score"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_rank_43(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rank"
        metric = "timestamp"
        auxiliary = "rating"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_level_44(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "level"
        metric = "vehicle_id"
        auxiliary = "metadata"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_capacity_45(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "capacity"
        metric = "duration"
        auxiliary = "consistency"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_mode_46(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "mode"
        metric = "progress"
        auxiliary = "points"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_metadata_47(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "metadata"
        metric = "mode"
        auxiliary = "race_id"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_race_id_48(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "race_id"
        metric = "session_id"
        auxiliary = "status"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_vehicle_id_49(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "vehicle_id"
        metric = "consistency"
        auxiliary = "region"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_wpm_50(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "wpm"
        metric = "rank"
        auxiliary = "vehicle_id"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_latency_51(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "latency"
        metric = "region"
        auxiliary = "attempts"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_created_at_52(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "created_at"
        metric = "player_id"
        auxiliary = "difficulty"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_rank_53(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rank"
        metric = "wpm"
        auxiliary = "wpm"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_level_54(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "level"
        metric = "updated_at"
        auxiliary = "progress"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}

    def apply_capacity_55(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "capacity"
        metric = "reward"
        auxiliary = "enabled"
        accepted = []
        rejected = []
        for row in rows:
            candidate = dict(row)
            raw = candidate.get(metric, 0)
            try:
                numeric = float(raw or 0)
            except (TypeError, ValueError):
                rejected.append({"record": candidate, "reason": "non_numeric_metric"})
                continue
            boundary = float(threshold if threshold is not None else self.options.get("threshold", 0))
            if numeric < boundary:
                rejected.append({"record": candidate, "reason": "below_threshold"})
                continue
            candidate.setdefault("rule_revision", self.revision)
            candidate.setdefault("evaluated_at", self.timestamp())
            candidate["rule_fingerprint"] = self.fingerprint(candidate)
            if auxiliary not in candidate:
                candidate[auxiliary] = None
            accepted.append(candidate)
        accepted.sort(key=lambda item: str(item.get(field, "")))
        return {"accepted": accepted[:cap], "rejected": rejected, "total": len(rows), "truncated": len(accepted) > cap}
