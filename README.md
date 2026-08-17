# ARENA exercise implementations

My worked ARENA exercises, collected from a local checkout of
[ARENA](https://github.com/callummcdougall/ARENA_3.0). Notebook outputs and
execution counters are intentionally removed so reviews and diffs focus on the
exercise prompts and my code answers.

The notebooks are snapshots of work in progress, not a replacement for the
ARENA course material or a claim that every optional exercise is complete.

## Progress

| Section | Work captured | Status |
| --- | --- | --- |
| 0.0 Prerequisites | Einops, tensor manipulation, indexing, probability, and einsum exercises | Answers captured |
| 0.1 Ray tracing | Initial 1D ray construction | Started |
| 0.2 CNNs & ResNets | Modules, training loop, convolutional layers, normalization, residual blocks, ResNet-34, and inference | Answers through ResNet inference captured |
| 0.3 Optimization | SGD, RMSprop, Adam, AdamW, and the start of modular finetuning | Optimizer answers captured; later material remains in progress |
| 0.4 Backprop | Core autodiff primitives through topological sorting and backpropagation | Core backprop answers captured |
| 1.1 Transformer from scratch | Transformer components, training loop, sampling, and optional completion logging | Core answers plus trainer and sampler captured |
| 1.2 Intro to mechanistic interpretability | Attention inspection, induction heads, ablations, logit attribution, and QK/OV circuit analysis | Core induction-head and circuit answers captured |
| 1.3.1 Linear probes | Activation extraction, PCA, probes, generalization, interventions, and attention probes | Implementations captured; later sections may need validation |
| 1.3.2 Function vectors | Hidden-state and function-vector interventions plus steering-vector work | Implementations captured; dependency setup needs to be rerun |
| 1.3.3 SAEs | SAE setup and max-activating-example retrieval | Started |
| 4.4 Persona vectors | Planned next | Not started in this repository yet |

## Repository layout

The notebooks retain their upstream directory names so each file can be mapped
back to the corresponding ARENA exercise set:

```text
chapter0_fundamentals/exercises/
chapter1_transformer_interp/exercises/
chapter4_alignment_science/exercises/part4_persona_vectors/  # next up
```

Only exercise notebooks with substantive personal work are included. Official
solution notebooks and untouched exercise sets are intentionally excluded.

## Comparing answers

Open a worked exercise notebook here beside the matching `_solutions.ipynb`
from the upstream ARENA checkout. Keeping the official solutions outside this
repository makes authorship clear, while retaining the original exercise-cell
structure makes side-by-side comparison straightforward.

After adding or running another notebook, remove its generated state again with:

```bash
python scripts/strip_notebook_outputs.py
```

## Running the notebooks

These notebooks use ARENA's tests, utilities, data, and model setup. Clone the
upstream repository separately, install its environment, and point the notebooks
to it:

```bash
git clone https://github.com/callummcdougall/ARENA_3.0.git
export ARENA_ROOT=/absolute/path/to/ARENA_3.0
```

Running the notebooks is optional for code comparison. If you do run them,
start Jupyter from this repository. The collected notebooks accept
`ARENA_ROOT` when run outside Colab and import their supporting modules from the
upstream checkout.

Several notebooks require model downloads, GPU memory, Hugging Face access, or
Weights & Biases authentication. Credentials are not stored here; use the
providers' environment variables or normal login flows.

## Provenance

The snapshots were collected from an ARENA checkout at upstream commit
`57a67659` (May 5, 2026). All exercise prompts and course scaffolding are by the
ARENA authors. The code filled into the exercise cells is my work.
