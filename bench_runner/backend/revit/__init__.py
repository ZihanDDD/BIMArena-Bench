"""Harness-side Revit backend (the agent never uses it — it drives Revit through the GUI only).

When the open application is Revit, `Toolbox.connect()` returns a `RevitToolbox` (this package)
instead of the Tapir-backed Archicad one, so the harness code is identical for both applications.

`RevitToolbox` is a THIN forwarder: it resolves `$id.field` cross-references (same as the
Archicad toolbox) and POSTs each request over HTTP to the BimAgent add-in's local server
(`addon/`, built with the native C# Revit API; the route contract is in `client.py`). The
add-in opens and saves projects, serves the model snapshot the grader compares, and applies the
atomic cases' scripted reference solutions, hiding the Revit-specific details (mm/m→feet,
type-vs-instance, room separation lines, transactions).
"""
