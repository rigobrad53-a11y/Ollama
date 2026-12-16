#!/usr/bin/env bash
set -euo pipefail

MODEL="${1:-mistral}"

if ! command -v ollama >/dev/null 2>&1; then
    echo "Installation d'Ollama..."
    curl -fsSL https://ollama.com/install.sh | sh
else
    echo "Ollama est déjà installé : $(ollama --version)"
fi

echo "Téléchargement du modèle « ${MODEL} » (gratuit, peut prendre quelques minutes)..."
ollama pull "${MODEL}"

echo "Test de génération..."
ollama run "${MODEL}" "Dis bonjour en une phrase."

echo
echo "Terminé ! Le serveur démarre automatiquement ; sinon : ollama serve"
echo "Essayez : python3 client.py --model ${MODEL} \"Bonjour !\""
