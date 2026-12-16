# Ollama — LLM gratuit en local

Projet d'installation et d'utilisation d'un grand modèle de langage (LLM) **100 % gratuit** avec [Ollama](https://ollama.com). Tout tourne sur votre machine : aucun frais d'API, aucune donnée envoyée en ligne.

## Prérequis

- Linux, macOS ou Windows (via WSL2)
- Environ 4 Go d'espace disque pour le modèle
- Optionnel : Docker et Docker Compose

## Démarrage rapide (installation native)

```bash
chmod +x install.sh
./install.sh            # installe Ollama + le modèle "mistral"
./install.sh llama3.2   # ou un autre modèle gratuit au choix
```

Le script installe Ollama, télécharge le modèle puis fait un test de génération.

## Démarrage rapide (avec Docker)

```bash
docker compose up -d
docker compose exec ollama ollama pull mistral
```

Le serveur est alors disponible sur `http://localhost:11434`.

## Interface web de chat 💬

Discutez avec votre modèle dans le navigateur, comme avec ChatGPT :

```bash
python3 chat.py
```

Ouvrez ensuite **http://localhost:8000** (le serveur doit rester allumé ; `Ctrl+C` pour l'arrêter). La liste des modèles installés apparaît en haut de la page, et les réponses s'écrivent en direct.

## Utiliser le modèle

Avec le client Python fourni (aucune dépendance externe, Python 3.8+) :

```bash
python3 client.py "Explique-moi ce qu'est un LLM en deux phrases."
python3 client.py --model llama3.2 "Résume le film Inception."
```

Directement en ligne de commande :

```bash
ollama run mistral
```

Via l'API HTTP (compatible avec beaucoup d'outils) :

```bash
curl http://localhost:11434/api/chat -d '{
  "model": "mistral",
  "messages": [{"role": "user", "content": "Bonjour !"}],
  "stream": false
}'
```

## Modèles gratuits suggérés

| Modèle      | Taille | Idéal pour                    |
|-------------|--------|-------------------------------|
| `mistral`   | ~4 Go  | Usage général, bon en français |
| `llama3.2`  | ~2 Go  | Machines légères               |
| `qwen2.5`   | ~4 Go  | Multilingue, code              |
| `gemma2`    | ~5 Go  | Usage général                  |

Voir la liste complète : `ollama run --help` ou https://ollama.com/library

## Contenu du dépôt

- `install.sh` — installation d'Ollama + téléchargement du modèle
- `docker-compose.yml` — Ollama en service Docker avec volume persistant
- `client.py` — client Python minimal pour l'API locale d'Ollama
- `chat.py` + `chat.html` — interface web de chat pour le navigateur
