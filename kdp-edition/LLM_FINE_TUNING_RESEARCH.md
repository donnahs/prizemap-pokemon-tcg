# Cheap LLM Fine-Tuning Research — 2026

## Best path for Matt: Unsloth + QLoRA + Ollama

### Cost breakdown (2026 real prices)

| Option | Cost | Hardware | Speed |
|---|---|---|---|
| **Unsloth on CPU (your laptop)** | $0 | CPU only, slow | Hours per epoch |
| **Google Colab free tier** | $0 | K80/T4 GPU | ~1hr per small model |
| **RunPod / Vast.ai spot GPU** | $0.30–$0.60/hr | RTX 3090/4090 | ~20min per epoch |
| **Lambda Labs cloud GPU** | $0.50/hr | A10 | ~15min per epoch |
| **Your own GPU (one-time)** | $500–$1000 | RTX 4070/4080 | Fast forever |

### Best small model to fine-tune

**Qwen3-4B** or **Phi-4-mini** or **Llama-3.2-3B**

Why:
- small enough to fit on 8-12GB VRAM
- good instruction-following
- permissive license
- works in Ollama after export

### Workflow

1. **Prepare dataset** (~100–500 examples)
   - Matt's own domain data (TCG coaching, electronics repair, game dev)
   - Format: `{"instruction": "...", "input": "...", "output": "..."}`

2. **Train with Unsloth**
   ```bash
   pip install unsloth
   # or
   uv pip install unsloth
   ```
   ```python
   from unsloth import FastLanguageModel
   model, tokenizer = FastLanguageModel.from_pretrained("qwen3-4b")
   # QLoRA config, train, save adapter
   ```

3. **Export to Ollama**
   ```bash
   # Save as GGUF or push to Ollama
   ollama create my-model -f Modelfile
   ```

4. **Test locally**
   ```bash
   ollama run my-model
   ```

### What you'd actually fine-tune it on

Best use for Matt:

- **TCG coaching assistant** — fine-tuned on your deck knowledge, matchup notes, turn scripts
- **Electronics repair assistant** — fine-tuned on your diagnostic patterns, fault-finding steps
- **Game design assistant** — fine-tuned on your design docs, mechanics, balance rules

### Realistic first experiment

Model:
```
Qwen3-4B
```
Dataset:
```
100 examples of "Matt's TCG coaching answers"
```
Cost:
```
$0 (your CPU) or $2 (spot GPU for 1 hour)
```
Time:
```
2-4 hours total (prep + train + export + test)
```

### Key tools

| Tool | What it does | Install |
|---|---|---|
| **Unsloth** | Fast fine-tuning with QLoRA | `pip install unsloth` |
| **Ollama** | Run models locally | already installed |
| **axolotl** | Alternative fine-tuning framework | `pip install axolotl` |
| **llama.cpp** | Quantize + run GGUF | `brew/aur` |
| **text-generation-webui** | GUI for testing | `git clone` |

### Cloud GPU spots (cheap)

| Provider | GPU | $/hr | Link |
|---|---|---|---|
| RunPod | RTX 3090 | $0.35 | runpod.io |
| Vast.ai | RTX 4090 | $0.50 | vast.ai |
| Lambda | A10 | $0.50 | lambdalabs.com |
| Google Colab | T4 | free | colab.research.google.com |

### Why not just use RAG instead?

RAG = retrieval-augmented generation (search your docs, feed to model)

When to use RAG:
- facts change often
- you have lots of docs
- don't want to retrain

When to use fine-tuning:
- you want the model to SPEAK like you
- you want it to know your specific patterns/decisions
- you have a consistent style/voice

**For Matt's use case: start with RAG (cheaper/faster), then fine-tune once you have 200+ good examples.**

## Next step

If Matt wants to try this:

1. Pick domain (TCG coaching = easiest)
2. Collect 50–100 "question + Matt's answer" pairs
3. Format as JSONL
4. Run one Unsloth training session on CPU first (free, slow)
5. If it works, rent GPU for 1hr to speed up
6. Export to Ollama
7. Test against real questions

Total time: one weekend.
Total cost: $0–$5.
