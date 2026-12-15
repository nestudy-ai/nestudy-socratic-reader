# Nestudy Socratic Reader

Start with one sentence that still puzzles you. [中文](README.md)

<img src="examples/mixtral/paper-map.svg" width="420" alt="Mixtral map with the question, method, conclusion and three sticking points">

<!-- Space for a real walkthrough recorded by the maintainer. -->

## Why read this way?

A summary can leave you wondering why a model needs to store eight experts if it uses only two at a time. Pick the line you find confusing. The assistant asks one or two focused questions, waits for your reply and explains the relevant passage or figure.

## Try these prompts

These previews show actual generated Markdown with simulated reader turns.

| Feature | Say | Preview |
| --- | --- | --- |
| Five-minute map | Read this paper with me | [Map](docs/images/map.png) |
| Follow-up | What does each symbol mean? | [Dialogue](docs/images/dialogue.png) |
| Question tree | Connect this sentence in section 3 to my last question | [Tree](docs/images/tree.png) |
| Retelling | Check my understanding | [Review](docs/images/retell.png) |
| Notes | Which figure should I revisit? | [Notes](docs/images/notes.png) |

## Three steps

1. Use [local Claude Code installation](docs/install-claude-code.md) or [Codex setup](docs/install-other-agents.md). After publication, replace `<github-user>` in this shell template with the publisher's account.

   ```sh
   claude plugin marketplace add <github-user>/nestudy-socratic-reader && claude plugin install nestudy-socratic-reader@nestudy-reader
   ```

2. Open your assistant in a writable directory. Supply a local paper PDF or arXiv ID such as `2401.04088v1`.
3. Say “Read this paper with me.” Say “just explain” to skip guiding questions until you explicitly resume them. Ask for a paper map image to render a portrait SVG.

If native reading fails, run `python -m pip install -r skills/socratic-paper-reader/requirements.txt` from the repository root in the assistant's Python 3.10+ environment. Rendering uses the standard library alone.

## Output

Look under `socratic-notes/<paper-slug>/` for [map.md](examples/mixtral/map.md), [questions.md](examples/mixtral/questions.md), [notes.md](examples/mixtral/notes.md) and optional [paper-map.svg](examples/mixtral/paper-map.svg). See also [remote auditing](examples/remote-audit/map.md) and [binary black holes](examples/gw150914/map.md). Each example folder contains all four outputs and links to the paper.

## Principles

Cite pages or sections, keep quotations in their original language, label additions “Beyond the paper” and acknowledge uncertainty. Retellings get specific feedback without grades or gates.

## Privacy and limits

The skill collects no data and needs no additional key. Its only network action during reading is fetching a requested paper from `arxiv.org` by ID or link. Temporary PDFs are deleted immediately after reading. Local scripts never upload files. Your assistant may send context to its own provider under its own terms and pricing. Check permissions and review notes before sharing.

Scans without text need OCR. Check complex math and columns against the page. Read long papers in sections to stay within context limits.

## More from Nestudy

[Nestudy](https://nestudy.com.cn/?utm_source=github&utm_medium=readme) is our online learning assistant for line-by-line questions about lectures, paper and textbook imports, question trees and review. Registration is free.

## Contributing, license and thanks

See [contributing](CONTRIBUTING.md), [security](SECURITY.md) and [changes](CHANGELOG.md). Licensed under [Apache-2.0](LICENSE). The sole optional runtime dependency, [pypdf 7.4.0](https://pypi.org/project/pypdf/7.4.0/), uses the compatible BSD-3-Clause license.

Thanks to the authors credited in each map with versioned links and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) attribution. Compatibility does not imply endorsement.
