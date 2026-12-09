"""Train TinyGPT on a small local text file.

Usage:
  python train.py --text sample.txt --steps 300

If sample.txt is absent, a tiny built-in teaching corpus is used. For meaningful
experiments, supply text you have rights to use.
"""
import argparse
from pathlib import Path
import torch
from model import TinyGPT


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", default="sample.txt")
    parser.add_argument("--steps", type=int, default=300)
    parser.add_argument("--block-size", type=int, default=64)
    args = parser.parse_args()
    if args.steps < 1:
        parser.error("--steps must be positive")
    default_text = ("Small models help us learn. Models predict the next token. " * 100)
    text = Path(args.text).read_text(encoding="utf-8") if Path(args.text).exists() else default_text
    vocab = sorted(set(text))
    stoi = {ch: i for i, ch in enumerate(vocab)}
    encode = lambda s: [stoi[c] for c in s]
    data = torch.tensor(encode(text), dtype=torch.long)
    if len(data) <= args.block_size + 1:
        raise SystemExit("Training text is too short for the selected block size.")
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = TinyGPT(len(vocab), block_size=args.block_size).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=3e-4)
    model.train()
    for step in range(args.steps):
        starts = torch.randint(0, len(data) - args.block_size - 1, (16,))
        x = torch.stack([data[i:i + args.block_size] for i in starts]).to(device)
        y = torch.stack([data[i + 1:i + args.block_size + 1] for i in starts]).to(device)
        logits = model(x)
        loss = torch.nn.functional.cross_entropy(logits.reshape(-1, len(vocab)), y.reshape(-1))
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()
        if (step + 1) % 50 == 0:
            print(f"step {step + 1}: loss={loss.item():.4f}")
    model.eval()
    prompt = torch.tensor([[encode(text[:1])[0]]], device=device)
    generated = []
    with torch.no_grad():
        for _ in range(300):
            context = prompt[:, -args.block_size:]
            probs = torch.softmax(model(context)[:, -1, :], dim=-1)
            next_id = torch.multinomial(probs, num_samples=1)
            prompt = torch.cat([prompt, next_id], dim=1)
            generated.append(vocab[next_id.item()])
    print("".join(generated))


if __name__ == "__main__":
    main()
