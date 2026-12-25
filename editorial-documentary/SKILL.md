---
name: editorial-documentary
description: Plan, fact-check, storyboard, edit or review evidence-led geopolitical and historical documentary videos, vertical Shorts and explainers. Use for editorial motion graphics, map-led explanations, archival visuals, documentary pacing, or adapting a long-form documentary into original short-form stories.
---

# Editorial documentary

Produce original, credible explanatory filmmaking. The guiding principle is simple: real-world evidence carries the story; animation explains relationships and mechanisms.

## 1. Establish the brief

Determine topic, audience, format (9:16, 16:9 or requested), target runtime, approved script, available narration, asset rights, output format, tool constraints and budget. Infer ordinary defaults if appropriate; ask only about decisions that block meaningful work. If a script or reference has already been approved, preserve it rather than restarting. If the user wants only an editing demo, stop after a playable preview, not a full campaign.

If only a script is requested, deliver clean spoken copy separately from source notes, pronunciation, beats and graphics.

## 2. Build the story around evidence

- Start with a concrete observation or consequence: a location, object, document, human-scale problem or striking number with a verified denominator.
- State what the audience is about to understand. Avoid unsupported mystery, exaggerated stakes and generic map intros.
- For a Short, use hook → contradiction or problem → explanation → consequence → resolution. Aim for one complete idea rather than a summary of an entire documentary.
- For long form, use hook → context → mechanism → escalating consequences → evidence-driven resolution. Choose the narrative structure to fit the facts; do not invent a dramatic conflict.
- Verify time-sensitive factual claims using credible primary sources where possible; distinguish confirmed events, estimates, disputed interpretations and counterfactuals. Maintain the source ledger in the storyboard package.
- Treat graphic evidence and spoken claims as one system. Never present synthesized or dramatized imagery as primary evidence. Clearly distinguish reenactment and hypothetical diagrams from real photographs.

## 3. Choose a visual vocabulary

Load [visual-language.md](references/visual-language.md) for detailed design and motion rules.

Choose a reason for each shot:
- Authentic imagery for people, places, infrastructure and consequences.
- An original diagram for a mechanism.
- A map for spatial context or geographical relationships.
- A labeled document excerpt for evidence.
- A restrained chart for a quantitative claim.
- Typographic emphasis for one indispensable term or figure, not as a substitute for visuals.

Use original illustrations, owned media or appropriately licensed assets. Record creator, source, license and transformations. Do not copy another creator's exact graphics, titles, branding or audiovisual sequences. No external protected music; use only rights-cleared music and sound, or silence when none is available. If the user authorizes a demo with no narration, use timing markers rather than fake narration.

## 4. Generate a production plan

Use [storyboard-template.json](templates/storyboard-template.json) and the [delivery checklist](references/delivery-checklist.md). A beat contains start/end seconds, spoken line, visual, reason, motion, evidence/rights, and transition. Beats must cover the timeline in order with no gaps or overlaps. Keep source IDs linked to real claims. For fictional illustrative content, mark it illustrative. Acknowledge what you couldn't verify.

If the user provides narration, analyze its actual timing and synchronize the visuals; do not invent or alter spoken lines without authorization. A proposed storyboard is not a finished video. If asked for an editable project, verify the resulting native format opens and assets remain linked where possible. If asked for a playable preview, export and inspect an actual video, or state that the renderer is unavailable.

## 5. Edit and review

Use visual variety deliberately. Establish a composed shot, reveal only what changes the audience's understanding, then give the viewer sufficient time to read. Match transitions to narrative logic. When the visual fails to explain the sentence, replace it rather than adding unnecessary effects.

Use appropriate typography, safe edges and actual phone playback for vertical videos. Check audio intelligibility, factual labels, spellings, framing, motion continuity, asset rights, and end-to-end playback. If available, use a small original preview for review before committing to a full render, especially on paid or credit-limited tools.

For a structured storyboard JSON, run the optional local validator:
    python scripts/validate_storyboard.py path/to/storyboard.json

Run it from this skill's directory. It checks timeline continuity, required fields, source references and basic types. Passing checks does not prove visual quality or factual accuracy; review the content independently.

## 6. Deliver the requested result

Return only the requested stage, plus concise limitations and meaningful next steps. Do not generate, publish or spend credits without the user's authorization. Preserve source media and originals; do not silently overwrite their project.
