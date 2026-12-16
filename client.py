import argparse
import json
import sys
import urllib.request


def chat(model: str, prompt: str, base_url: str) -> str:
    payload = json.dumps(
        {
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        f"{base_url}/api/chat",
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        return json.load(resp)["message"]["content"]


def main() -> None:
    parser = argparse.ArgumentParser(description="Client pour un LLM gratuit via Ollama")
    parser.add_argument("prompt", nargs="+", help="Question à poser au modèle")
    parser.add_argument("--model", default="mistral", help="Nom du modèle (défaut : mistral)")
    parser.add_argument("--url", default="http://localhost:11434", help="URL du serveur Ollama")
    args = parser.parse_args()

    try:
        print(chat(args.model, " ".join(args.prompt), args.url))
    except Exception as exc:
        sys.exit(
            f"Erreur : {exc}\n"
            "Vérifiez qu'Ollama est lancé (ollama serve) et que le modèle est présent "
            "(ollama pull <model>)."
        )


if __name__ == "__main__":
    main()
