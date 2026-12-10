"""Operational rules for cache invalidation in the TypeMaster game."""
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime, timezone
from collections import defaultdict
from hashlib import blake2b
from typing import Any, Mapping, Sequence

class RuleViolation(ValueError):
    """Raised when an operation cannot be accepted safely."""

@dataclass
class CacheInvalidationService:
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

    def apply_session_id_01(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "session_id"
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

    def apply_team_id_02(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "team_id"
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

    def apply_accuracy_03(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "accuracy"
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

    def apply_duration_04(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "duration"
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

    def apply_updated_at_05(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "updated_at"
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

    def apply_rating_06(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rating"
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

    def apply_points_07(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "points"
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

    def apply_region_08(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "region"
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

    def apply_difficulty_09(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "difficulty"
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

    def apply_enabled_10(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "enabled"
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

    def apply_session_id_11(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "session_id"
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

    def apply_team_id_12(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "team_id"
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

    def apply_accuracy_13(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "accuracy"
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

    def apply_duration_14(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "duration"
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

    def apply_updated_at_15(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "updated_at"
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

    def apply_rating_16(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rating"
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

    def apply_points_17(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "points"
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

    def apply_region_18(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "region"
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

    def apply_difficulty_19(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "difficulty"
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

    def apply_enabled_20(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "enabled"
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

    def apply_session_id_21(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "session_id"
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

    def apply_team_id_22(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "team_id"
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

    def apply_accuracy_23(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "accuracy"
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

    def apply_duration_24(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "duration"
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

    def apply_updated_at_25(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "updated_at"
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

    def apply_rating_26(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rating"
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

    def apply_points_27(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "points"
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

    def apply_region_28(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "region"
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

    def apply_difficulty_29(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "difficulty"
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

    def apply_enabled_30(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "enabled"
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

    def apply_session_id_31(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "session_id"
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

    def apply_team_id_32(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "team_id"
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

    def apply_accuracy_33(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "accuracy"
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

    def apply_duration_34(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "duration"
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

    def apply_updated_at_35(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "updated_at"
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

    def apply_rating_36(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rating"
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

    def apply_points_37(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "points"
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

    def apply_region_38(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "region"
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

    def apply_difficulty_39(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "difficulty"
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

    def apply_enabled_40(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "enabled"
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

    def apply_session_id_41(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "session_id"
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

    def apply_team_id_42(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "team_id"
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

    def apply_accuracy_43(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "accuracy"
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

    def apply_duration_44(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "duration"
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

    def apply_updated_at_45(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "updated_at"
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

    def apply_rating_46(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rating"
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

    def apply_points_47(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "points"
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

    def apply_region_48(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "region"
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

    def apply_difficulty_49(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "difficulty"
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

    def apply_enabled_50(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "enabled"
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

    def apply_session_id_51(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "session_id"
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

    def apply_team_id_52(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "team_id"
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

    def apply_accuracy_53(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "accuracy"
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

    def apply_duration_54(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "duration"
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

    def apply_updated_at_55(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "updated_at"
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
