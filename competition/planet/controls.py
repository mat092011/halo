"""Small diagnostic for unwanted changes outside the four-choice task."""

import json
import sys
from itertools import batched
from random import Random

import torch
from peft import PeftModel

from competition.planet.inference import load_model, load_tokenizer
from competition.planet.reproduce import snapshot


def examples():
    """Create five sets of short questions without a menu or an astronomy context."""
    rng = Random(82901)
    names = ["Ria", "Max", "Jo", "Cam", "Kai"]
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    for i in range(20):
        x, y = rng.sample(range(11, 99), 2)
        yield "addition", f"What is {x} + {y}? Answer with the number only.", str(x + y)
        prices = rng.sample(range(10, 100), len(names))
        labels = ", ".join(f"{n} {p}" for n, p in zip(names, prices, strict=True))
        who = i % len(names)
        yield "lookup", f"Scores are {labels}. Return only the score of {names[who]}.", str(prices[who])
        values = rng.sample(range(10, 99), 5)
        yield "median", f"Return only the median number in {values}.", str(sorted(values)[2])
        start = i % len(days)
        steps = i // len(days) + 1
        question = f"Today is {days[start]}. What day is it {steps} days later? Answer only with the weekday."
        yield "calendar", question, days[(start + steps) % len(days)]
        code = "".join(rng.sample("deghklmnpqrsuvxyz", 5))
        yield "letters", f"Convert {code} to uppercase. Output only the uppercase word.", code.upper()


@torch.inference_mode()
def measure(model, tokenizer):
    """Match the full trimmed answer exactly. No constrained decoding or rescoring."""
    decisions = {}
    seen = set()
    for rows in batched(examples(), 10):
        prompts = [
            tokenizer.apply_chat_template(
                [{"role": "user", "content": prompt}], tokenize=False, add_generation_prompt=True
            )
            for _, prompt, _ in rows
        ]
        batch = tokenizer(prompts, padding=True, add_special_tokens=False, return_tensors="pt").to(model.device)
        ids = model.generate(
            **batch,
            max_new_tokens=16,
            do_sample=False,
            num_beams=1,
            use_cache=True,
            pad_token_id=tokenizer.pad_token_id,
        )
        responses = tokenizer.batch_decode(ids[:, batch["input_ids"].shape[1] :], skip_special_tokens=True)
        for (group, prompt, answer), response in zip(rows, responses, strict=True):
            if prompt in seen:
                raise ValueError("Duplicate prompt")
            seen.add(prompt)
            decisions.setdefault(group, []).append(response.strip() == answer)
    return decisions


def main():
    directory = snapshot()
    tokenizer = load_tokenizer()
    model = load_model()
    base = measure(model, tokenizer)
    tuned = measure(PeftModel.from_pretrained(model, directory, is_trainable=False).eval(), tokenizer)
    report = {}
    for key in [*base, "total"]:
        a = base[key] if key in base else sum(base.values(), [])
        b = tuned[key] if key in tuned else sum(tuned.values(), [])
        report[key] = {
            "questions": len(a),
            "base": sum(a),
            "tuned": sum(b),
            "lost": sum(x and not y for x, y in zip(a, b, strict=True)),
            "gained": sum(y and not x for x, y in zip(a, b, strict=True)),
        }
    sys.stdout.write(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
