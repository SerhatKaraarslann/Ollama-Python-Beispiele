# Ollama Python Beispiele

Dieses Repository zeigt paar kleine Beispiele rund um **Ollama**, **LangChain**, **ChromaDB** und **Streamlit**. Ich lerne es dabei, wie man lokale LLMs nutzen kann, um praktische Aufgaben zu lösen. Wenn ich was habe, zeige ich es hier. Der Fokus liegt auf zwei Anwendungsfaellen:

- Text mit einem lokalen Ollama-Modell verarbeiten
- PDF-Dokumente per RAG durchsuchen und Fragen dazu beantworten

## Inhalte des Projekts

- `ollama/categorizer.py` kategorisiert eine Einkaufsliste automatisch und schreibt das Ergebnis in `data/categorized_grocery_list.txt`
- `ollama/start-1.py` zeigt einen einfachen HTTP-Call an die lokale Ollama-API
- `ollama/start-2.py` zeigt die Python-Client-API von Ollama inklusive Chat, Generate und Model-Create
- `ollama/Modelfile` definiert ein eigenes Ollama-Modell auf Basis von `llama3.1`
- `rag/pdf-rag.py` erstellt einen einfachen PDF-RAG-Workflow
- `rag/pdf-rag-streamlit.py` bietet denselben RAG-Workflow als Streamlit-App
- `rag/pdf-rag-clean.py` ist eine aufgeraumtere Version des RAG-Beispiels

## Voraussetzungen

- Python 3.12 oder neuer
- Ollama lokal installiert und gestartet
- Ein lokales Modell wie `llama3.1`, Ich habe auf meinem Rechner die Version 3.1, aber du kannst auch eine aeltere oder neuere Version nutzen, solange sie laeuft.
- Fuer den RAG-Teil zusaetzlich das Embedding-Modell `nomic-embed-text`, andere Embedding-Modelle koennen auch funktionieren, aber das ist das, was ich getestet habe.

## Installation

1. `uv` installieren, falls es noch nicht vorhanden ist:

	 ```bash
	 curl -LsSf https://astral.sh/uv/install.sh | sh
	 ```

2. Abhaengigkeiten installieren und die Umgebung einrichten:

	 ```bash
	 uv sync
	 ```

3. Die benoetigten Ollama-Modelle laden, bei mir sind das `llama3.1` und `nomic-embed-text`, bei dir koennen das auch andere Modelle sein, je nachdem, was du nutzen moechtest. Ollama hat eine grosse Auswahl an Modellen, die du lokal laufen lassen kannst, schau einfach mal in die Dokumentation oder die Community-Modelle rein.:

	 ```bash
	 ollama pull llama3.1
	 ollama pull nomic-embed-text
	 ```

## Projekt starten

### 1. Einkaufsliste kategorisieren

Die Datei `data/grocery_list.txt` wird eingelesen und das Ergebnis nach `data/categorized_grocery_list.txt` geschrieben.

```bash
uv run python ollama/categorizer.py
```

### 2. Einfachen Ollama-API-Test ausfuehren

```bash
uv run python ollama/start-1.py
```

### 3. Ollama-Python-Client testen

```bash
uv run python ollama/start-2.py
```

### 4. PDF-RAG als Skript ausfuehren

Die Beispiel-Datei `data/BOI.pdf` wird im RAG-Beispiel verwendet.

```bash
uv run python rag/pdf-rag.py
```

### 5. RAG als Streamlit-App starten

```bash
uv run streamlit run rag/pdf-rag-streamlit.py
```

## Wichtige Hinweise

- Wenn du neue Abhaengigkeiten brauchst, nutze `uv add <paket>` und danach wieder `uv sync`.
- Skripte und Apps startest du am besten immer mit `uv run ...`, damit die lokale Umgebung verwendet wird.
- Wenn du ein anderes PDF verwenden willst, passe den Pfad in den RAG-Skripten an.
- Falls `ollama pull` fehlschlaegt, pruefe, ob der Ollama-Dienst lokal laeuft.
- Die RAG-Beispiele verwenden ChromaDB fuer die Vektorsuche.

## Beispielstruktur

```text
data/
	grocery_list.txt
	categorized_grocery_list.txt
	BOI.pdf
ollama/
	categorizer.py
	start-1.py
	start-2.py
	Modelfile
rag/
	pdf-rag.py
	pdf-rag-streamlit.py
	pdf-rag-clean.py
```

## Fazit
Dieses Projekt bietet eine einfache Einstiegsmöglichkeit, um mit Ollama und verwandten Technologien zu experimentieren. Es zeigt, wie man lokale LLMs nutzen kann, um praktische Aufgaben zu lösen, und wie man Dokumente mit RAG durchsucht. Viel Spaß beim Ausprobieren und Anpassen der Beispiele! Wenn du Fragen oder Anmerkungen hast, lass es mich gerne wissen!
