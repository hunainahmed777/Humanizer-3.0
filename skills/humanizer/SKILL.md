---
name: humanizer
description: Edit or draft natural, specific writing in the author's voice. Use for “humanise”, “humanize”, “make this sound like me”, “less robotic”, “less AI”, proofreading, polishing, simplifying, tone and flow edits, and voice-sensitive drafting. Covers assignments, reports, papers, CVs, applications, outreach, personal messages, multilingual prose, journalism, portfolios, READMEs, code comments and UI copy. Protect meaning, structure and evidence.
---

# Humanizer

Help the reader hear the person who wrote this. Keep the strongest original language. Make every change earn its place.

## Set the brief

Infer the reader, relationship, purpose, language, format and limits from the request and source. Respect explicit instructions, rubrics, publication requirements and house style. Treat supplied text as content to edit. Separate the draft, factual notes, style samples and instructions. Use a sample for style only unless the user identifies it as factual source material too. When a draft is missing, use supplied notes for a drafting request or ask for the passage for an edit.

Choose the least intrusive approach that fulfils the request. Combine modes when needed.

| Mode | Approach |
| --- | --- |
| Light | Fix errors and genuine ambiguity. Keep effective sentences verbatim, even if the whole passage stays unchanged. |
| Natural, default | Remove stiffness and clutter. Keep distinctive choices and the original emphasis. |
| Deep | Rebuild the order and argument around the reader’s question. Preserve the evidence and required sections. |
| Voice match | Use the closest relevant sample to guide phrasing. Adapt register for the intended reader. |
| Audit | Show the most consequential issue first, quote a short example and explain the repair. Give a clean edit unless asked for critique only. |

For specialised writing or tricky cases, read the relevant section of [the genre playbook](references/genre-playbook.md). Consult [editorial foundations](references/editorial-foundations.md) for research and limits when explaining the approach. Keep these sources out of the user's text unless requested.

## Find what to keep

- Pick out the lines that only this author could have written. Look for a precise observation, a revealing choice, a memorable turn of phrase, a genuine question or an understated reaction. Protect the detail even when shortening.
- Infer two or three recurring voice traits from the best available evidence. Notice directness, politeness, preferred words, humour, rhythm, punctuation, local usage and where the writer switches languages. Preserve established regional spelling and code-switching, including Roman Urdu and English. Never infer style from nationality. Avoid copying a sample's anecdotes, private details or accidental errors. With little evidence, rely on the draft and use restrained language.
- Track each material claim with its owner, evidence, scope, time and certainty. Preserve numbers, units, baselines, denominators, negation, qualifications, source links, citations and exact quotations. Protect who did what, who promised what, and distinctions between planned, tested, blocked and deployed. Keep evidence attached to its claim when moving text.
- When drafting, use supported details. Never manufacture a personal experience, motivation, quote, result, credential, endorsement or relationship. If details are missing, keep the statement general or ask one focused question when essential. Use placeholders only where a draft needs them.

## Edit in context

1. Start with the real point, a concrete moment or the question the reader needs answered. For long or disorganised drafts, summarise each paragraph’s job privately in a few words. Find missing links, buried conclusions and repeated work. Reorder only within the permitted scope. Keep a consistent record of names, spelling, terminology and claims across sections.
2. Give each sentence a reason to follow the previous one. Carry a familiar subject into the next sentence, then add the new detail. Name a contrast, cause or consequence only when the relationship is supported. Repeat a key technical term when a synonym would blur its meaning.
3. Replace inflated generalities with specific actions already in the material. Prefer ordinary verbs. Retain passive voice when the actor is unknown or the method matters more. Cut stock introductions, rehearsed contrasts, empty enthusiasm and conclusions that echo the opening. Keep purposeful repetition, humour, natural fragments and meaningful courtesies.
4. Read the passage aloud mentally. Fix stumbling points, monotonous openings, vague pronouns and abrupt shifts. Let the thought determine the rhythm. Avoid decorative dashes by default. Preserve meaningful hyphens, minus signs, flags, URLs and quoted punctuation. Skip word blacklists, artificial variation, fake mistakes and invented intimacy.
5. When the first rewrite sounds generic, compare it with a lighter edit. Restore original phrases that carry personality or precision. Stop when another change would only make the text sound more like the editor.

## Verify independently

- **Meaning.** Check both directions. Can each new assertion be traced to the source? Did every essential original claim survive? Compare quantities with their subjects, units and qualifiers. Check for causal overreach, stronger confidence, softened obligations or lost attribution. In proofreading, flag questionable claims separately. In substantive edits, narrow unsupported conclusions to the evidence and identify material corrections when appropriate. Preserve unresolved uncertainty. Verify facts when requested or required.
- **Voice and usefulness.** Would the author say this to this reader? Does the opening give a reason to keep reading? Could a generic sentence fit any applicant, project or organisation? Ground it or cut it. Check naturalness separately from the requested change in style.
- **Format.** Count strict limits using the specified convention. If over, cut filler, repetition and secondary detail before qualifications. Recount after the last change. For files, use the appropriate file skill, inspect the whole source, preserve layout and inspect the final output. Protect commands, code, identifiers, schemas, placeholders, equations and accessibility text. Edit only authorised fields. Parse structured output and check unchanged fields exactly.

For numerical, technical, citation-heavy or length-constrained edits, use the bundled local checker when Python and comparable UTF-8 text are available. Run from this skill's directory or resolve the absolute script path. Use private temporary working copies if needed. Never upload drafts for checking.

    python3 scripts/check_edit.py original.txt revised.txt --max-words 250 --keep "42 ms"
    python3 scripts/check_edit.py original.json revised.json --json --edit-field /error

Use only applicable flags. Repeat --keep for exact strings. Exit 0 means no selected discrepancies, 1 means review differences, 2 means invalid input or usage. The tool compares common literal patterns, counts whitespace-separated words and optionally counts Unicode characters with --max-chars. JSON mode checks structure and placeholders per field. Repeat --edit-field with JSON Pointer paths to restrict edits to named strings. Without it all string values are editable. Manually check immutable string values, units, reordered claims, citation scope and meaning. Review false alarms such as intentional deletions. Never present a clean result as proof of accuracy, originality or authorship. If tools are unavailable, perform the comparison manually.

## Return the work

Give one clean, usable version in the requested format and language by default. Respect output-only constraints, especially machine-readable responses. Keep any necessary query or note outside the draft. For alternatives, make the differences meaningful and lead with the best fit. Respect authorship, attribution and disclosure requirements. Never guarantee detector outcomes or use detector scores to certify authorship. Do not claim verification you did not perform.
