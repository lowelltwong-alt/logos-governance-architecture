# Claim Objects

## Purpose

This folder is the entry point for governed claim objects in the Logos repository.

Claims are first-order reasoning objects that preserve:
- subject
- predicate
- object
- epistemic status
- trust zone
- review posture
- evidence references
- lineage

## Why this layer exists

Important reasoning should not remain only in prose or in bare graph edges.

## Recommended first claims

The first reference-slice claims should connect:
- Genesis 1:26-28
- image of God
- anthropology
- stewardship
- vocation
- Hebrew lexical terms such as `tselem` and `demut`

## Optional fields added 2026-12-09

- `scripture_refs`: plain Scripture references (for example `Genesis 9:6`) that a claim rests on, for texts that do not yet have their own scripture text node. `evidence_refs` stays limited to IDs that resolve to repository objects.
- `application_status: prudential_application`: marks a claim whose step from theology to an AI-governance node is a wise, recommended application rather than a direct biblical command. Such claims use `epistemic_status: inferred`.

A claim should not list its own object as evidence for itself.
