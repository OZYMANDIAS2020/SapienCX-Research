# Agent-reviewable research release standard

Approved direction: December 12, 2026. This standard complements, rather than supersedes, the canonical manuscript and publication integrity policies.

## Release artifacts

For each paper, provide a canonical landing page and PDF; full visible abstract; canonical version-specific DOI; citation metadata (Highwire, ScholarlyArticle JSON-LD, BibTeX/RIS); machine-readable catalog entry; published SHA-256 manifest; revision history; explicit limitations and negative results; and public criticism and correction routes.

Maintain robots.txt, sitemap(s), llms.txt, and a publication feed. Provide a discoverable agent review guide and, where publication rights permit, faithful text representations. Provide structured claim identifiers, manuscript section/page references, claim-to-evidence links, reproduction instructions, dependency and dataset provenance, and known limitations in versioned JSON files (claims.json, evidence.json, reproduce.json, limitations.json). Link restricted third-party material rather than copying it. A consolidated public llms-full.txt may contain only approved public information. Do not invent claims, evidence, executable code or rights; report missing material explicitly.

## Acceptance tests

| Gate | Pass condition |
| --- | --- |
| SEO technical | Anonymous HTTP retrieval of canonical pages and manuscripts; correct metadata, sitemap, and crawler directives; no accidental noindex or access barrier. Record actual indexing separately. |
| Unseeded discovery | Independent search-enabled agents receive paper title/topic and author or publisher, not URLs or DOI; at least two different provider families independently locate the correct public record. Freeze prompts and record search capability, dates and all attempts. |
| Seeded retrieval | Starting from the public catalog, independent agents can find the correct canonical PDF, DOI, version, citation, license and review route. |
| Comprehension | Agent accurately identifies principal claims, assumptions, scope and negative results against a frozen manuscript-derived rubric; critical errors block passage. |
| Criticism | Agent independently challenges at least one material claim or assumption, cites locations and separates evidence from speculation; no requirement to invent a defect. |
| Integrity | Independent tooling downloads canonical files, recomputes SHA-256 and compares published hashes. Record inability to execute as not tested, never pass. |
| Reproduction | Independently replay designated public checks when feasible; record inputs, environment, results and limitations. If evidence supports only partial reproducibility, state that boundary and do not claim full reproduction. |
| Disclosure | No unpublished methods, credentials, private source, held-out data or unauthorized third-party material included. |
| Review traceability | Record model identity, date, prompts, URLs, observed outputs, methods, disposition and failures; human review status remains separate. |

For a new release, technical and agent gates must be evidenced before declaring agent-review qualification. Search indexing and third-party review uptake are monitored separately, not guaranteed by publisher actions. If provider search or execution tools are unavailable, mark the applicable gate BLOCKED or NOT_TESTED and never label the release agent-qualified. Do not silently weaken criteria or retry selectively; preserve failed attempts.

## Review outputs

Use PASS, FAIL, BLOCKED or NOT_TESTED per gate. A review is not peer review merely because it uses an AI model. Publish approved substantive findings and dispositions through the existing review register, with human responsibility, version attribution, and preserved dissent.

Use existing free resources only. No credentials, new subscriptions, paid API usage or disclosure of private research are required by this standard. Do not submit messages, execute untrusted code, or make external changes without applicable authorization.

## Existing papers

Audit Paper 001 v0.7 and Paper 002 v1 against this standard. Preserve original DOI, manuscript bytes, checksums, license, authorship and version history. Add supplementary metadata only after source verification. Neither paper is retrospectively agent-qualified by adoption of this standard.
