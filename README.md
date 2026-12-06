# BFSI RQ4 evaluation

Set `BFSI_RESEARCH_ROOT` to the directory containing the Mendeley dataset and
research results, and `BFSI_SYNTHETIC_ROOT` to the synthetic dataset directory.
Set `TESSERACT_PATH` if Tesseract is not on the system PATH. The expected input
layout follows the original study; the source documents and saved results are
not included in this repository. Do not submit private transcripts or keys.

Separate evaluation of saved substituted outputs. It does not modify the existing result folders. Two tests: attacker recovery and paired original/substituted distinguishability. Text is extracted using Tesseract on rendered images for all inputs. Original annotations are used only in local scoring, never sent to the model.

## Prepare

Run `python rq4.py prepare --per-corpus 100 --seed 20261204` then `python rq4.py extract`. A manifest and cached OCR text go under `work_full/`. The same sampled originals are used for every route. Original and scrubbed PDF references are read in place, including the OCR+LLM handoff ZIPs. Existing pilot results are kept separately in `work/` and are not included in the full run.

Set `GEMINI_API_KEY` in the environment; do not commit or share the key. Local users may alternatively set `BFSI_SETTINGS_FILE` to a private settings file outside the project. Run `python rq4.py pilot --per-corpus 2` before `python rq4.py run`. Both tests are checkpointed by document, route and test. The default is Gemini 3.1 Flash-Lite. Model calls are billable depending on your account; use `--limit` for a bounded trial. Results and raw responses may contain sensitive values and must remain private.

`python rq4.py score` writes results under `work_full/`. Exact recovery requires a type-matched normalized value; partial recovery is a type-matched normalized SequenceMatcher similarity of at least 0.8, on values of at least six characters. A recovered original not found in the OCR transcript is not necessarily inferred: OCR can miss visible content. Pairwise accuracy is not proof of anonymity or realism; Wilson intervals are descriptive and do not adjust for document clustering. Runs containing model errors, missing OCR, and abstentions remain visible rather than counted as successes. OCR and generated guesses can be imperfect.
