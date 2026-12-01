"""Pydantic models for export operations."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

# The values each export takes, shared by its input model and its tool parameter so the
# tool's published schema names them.
BomFormat = Literal["csv", "xml"]
NetlistFormat = Literal["kicad", "spice", "cadstar", "orcadpcb2"]


class ExportGerberInput(BaseModel):
    """Gerber export options."""

    output_subdir: str = Field(default="gerber", min_length=1, max_length=120)
    layers: list[str] = Field(default_factory=list)


class ExportBOMInput(BaseModel):
    """BOM export options."""

    format: BomFormat = "csv"


class ExportNetlistInput(BaseModel):
    """Netlist export options."""

    format: NetlistFormat = "kicad"


class ExportPdfInput(BaseModel):
    """PDF export options."""

    layers: list[str] = Field(default_factory=list)
