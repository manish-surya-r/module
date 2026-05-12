"""Shared type aliases for GraphKit."""

from __future__ import annotations

from collections.abc import Hashable
from typing import TypeVar

Node = TypeVar("Node", bound=Hashable)
