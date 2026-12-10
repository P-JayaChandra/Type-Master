"""Operational rules for inventory reservations in the TypeMaster game."""
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime, timezone
from collections import defaultdict
from hashlib import blake2b
from typing import Any, Mapping, Sequence

class RuleViolation(ValueError):
    """Raised when an operation cannot be accepted safely."""

@dataclass
class InventoryReservationsService:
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

    def apply_capacity_01(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "capacity"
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

    def apply_mode_02(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "mode"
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

    def apply_metadata_03(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "metadata"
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

    def apply_race_id_04(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "race_id"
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

    def apply_vehicle_id_05(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "vehicle_id"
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

    def apply_wpm_06(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "wpm"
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

    def apply_latency_07(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "latency"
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

    def apply_created_at_08(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "created_at"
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

    def apply_rank_09(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rank"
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

    def apply_level_10(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "level"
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

    def apply_capacity_11(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "capacity"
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

    def apply_mode_12(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "mode"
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

    def apply_metadata_13(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "metadata"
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

    def apply_race_id_14(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "race_id"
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

    def apply_vehicle_id_15(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "vehicle_id"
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

    def apply_wpm_16(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "wpm"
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

    def apply_latency_17(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "latency"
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

    def apply_created_at_18(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "created_at"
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

    def apply_rank_19(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rank"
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

    def apply_level_20(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "level"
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

    def apply_capacity_21(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "capacity"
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

    def apply_mode_22(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "mode"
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

    def apply_metadata_23(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "metadata"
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

    def apply_race_id_24(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "race_id"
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

    def apply_vehicle_id_25(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "vehicle_id"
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

    def apply_wpm_26(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "wpm"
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

    def apply_latency_27(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "latency"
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

    def apply_created_at_28(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "created_at"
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

    def apply_rank_29(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rank"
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

    def apply_level_30(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "level"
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

    def apply_capacity_31(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "capacity"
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

    def apply_mode_32(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "mode"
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

    def apply_metadata_33(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "metadata"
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

    def apply_race_id_34(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "race_id"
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

    def apply_vehicle_id_35(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "vehicle_id"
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

    def apply_wpm_36(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "wpm"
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

    def apply_latency_37(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "latency"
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

    def apply_created_at_38(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "created_at"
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

    def apply_rank_39(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rank"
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

    def apply_level_40(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "level"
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

    def apply_capacity_41(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "capacity"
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

    def apply_mode_42(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "mode"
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

    def apply_metadata_43(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "metadata"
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

    def apply_race_id_44(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "race_id"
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

    def apply_vehicle_id_45(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "vehicle_id"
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

    def apply_wpm_46(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "wpm"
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

    def apply_latency_47(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "latency"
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

    def apply_created_at_48(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "created_at"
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

    def apply_rank_49(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "rank"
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

    def apply_level_50(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "level"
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

    def apply_capacity_51(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "capacity"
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

    def apply_mode_52(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "mode"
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

    def apply_metadata_53(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "metadata"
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

    def apply_race_id_54(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "race_id"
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

    def apply_vehicle_id_55(self, values, *, threshold=None, maximum=500):
        """Apply a bounded domain rule and return an auditable result."""
        rows = self.records(values)
        cap = max(0, min(int(maximum), 5000))
        field = "vehicle_id"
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
