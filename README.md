# Editorial Documentary — Agent Skill (draft v0.1)

A portable set of original instructions for documentary editing and explanatory storytelling. Use with an Agent Skills-compatible assistant to produce evidence-led plans for horizontal documentaries and vertical Shorts. It is independent of any third-party channel and does not include proprietary media, editing project files, narration or templates from an actual channel.

The skill guides scene selection, factual research, rights checks, storyboards, and review. It does not furnish an editing application or guarantee a finished render, audience retention or views.

## Use

Copy the entire `editorial-documentary/` folder into your assistant's supported skills directory. Consult the [Agent Skills format](https://agentskills.io/home), [Codex skills documentation](https://developers.openai.com/plugins/concepts/skills), or your client's installation guidance. In Codex, invoke the installed skill explicitly with `$editorial-documentary`. In Claude Code, use `/editorial-documentary` when the skill appears in its skill menu. Installation and invocation may depend on client and version.

Example request: "Use editorial-documentary to create a 30-second original vertical explainer on my topic. Deliver a fact-checked script and storyboard with a source ledger. No render, no paid tools."

To validate a structured storyboard from the skill directory:

    python scripts/validate_storyboard.py templates/storyboard-template.json

The sample is a fictional diagram demonstration, not historical footage. The validator only checks structure; it does not verify truth, copyright clearance, editorial merit or actual rendering.

## Status
Draft. Local structure and validator tests are possible without publishing. Test the skill in Codex and Claude with representative prompts before claiming compatibility or repeatable editorial outcomes.
