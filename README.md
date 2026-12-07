<div align="center">

<h1>Polyglot Engine</h1>

<p><strong>Type a sentence. Pick a language. Read it and hear it.</strong></p>

<p>A small web app that translates text between English, French, Spanish, German, Yoruba, Igbo and Hausa, then speaks the result out loud.</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/App-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="MIT License">
</p>

</div>

![Polyglot Engine app](docs/screenshot.png)

---

## What is Polyglot Engine?

Polyglot Engine is a translator you use in your web browser.

You type some words, choose the language they are written in, choose the language you want, and press **Translate**. The translated words appear on the screen, and a small audio player lets you listen to them.

It is a good first project for learning how a Python program can talk to online services and show the answer on a web page.

## How it works

1. **You type** some text and pick a "from" language and a "to" language.
2. **Google Translate** turns the text into the new language. Polyglot Engine reaches it through a Python library called `deep-translator`.
3. **Google Text-to-Speech** turns the translated text into a sound file. The library for that is called `gTTS`.
4. **Streamlit** shows the text and the audio player on a web page.

```mermaid
flowchart LR
    A[You type text] --> B[Streamlit page]
    B --> C[deep-translator<br/>Google Translate]
    C --> D[Translated text]
    D --> E[gTTS<br/>Google Text-to-Speech]
    E --> F[Audio player]
```

Everything is in one file, [`translator_app.py`](translator_app.py), about 65 lines long. It is easy to read.

## Languages you can pick

| Language | Language | Language | Language |
|---|---|---|---|
| English | French | Spanish | German |
| Yoruba | Igbo | Hausa | |

Want another language? Add one more line to the `languages` list in `translator_app.py`, using the language's short code (for example `"Italian": "it"`).

## Quick start

You need:

- Python 3.10 or newer (tested on Python 3.13)
- `pip` (it comes with Python)
- Git
- An internet connection, because the translating and speaking are done by Google's online services

### 1. Download the project

```bash
git clone https://github.com/samueladebisi-dev/Polyglot-Engine.git
cd Polyglot-Engine
```

### 2. Make a virtual environment

A virtual environment keeps this project's packages away from your other Python projects.

**macOS / Linux**

```bash
python -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install what the app needs

```bash
pip install streamlit deep-translator gTTS
```

The repository also has a `requirements.txt` with an exact list of versions. You can use it instead (`pip install -r requirements.txt`), but it is much longer because it also contains tools the app does not need, such as Jupyter.

### 4. Run it

```bash
streamlit run translator_app.py
```

Streamlit prints a web address, usually http://localhost:8501. Open it in your browser. Keep the terminal window open while you use the app. Press `Ctrl+C` in the terminal to stop it.

## How to use it

1. Type or paste your text into the big box.
2. Choose the **Source Language** (the language you wrote in).
3. Choose the **Target Language** (the language you want).
4. Press **Translate**.
5. Read the result, and press play on the audio player to hear it.
6. Press **Clear** to start again.

If you press Translate with an empty box, the app asks you to enter some text. If the online service cannot be reached, it shows "Translation failed. Try again."

## Things to know

- **Needs the internet.** Translating and speaking both use Google's online services. With no connection, translation fails.
- **The voice is English.** The audio is made with gTTS's default settings, which use an English voice. Text translated into French, Yoruba or another language is therefore read with English pronunciation. Making the voice match the target language would need a small code change.
- **Machine translation can be wrong.** It is good for everyday sentences. For anything important, ask a person who speaks the language.
- **Audio can be missing.** If gTTS cannot make audio for some text, the app shows "Audio not available for this language".
- **Not your own AI.** The app does not contain a translation model. It sends your text to Google's services, so do not type private information into it.

## What it is built with

| Part | What it does |
|---|---|
| [Python](https://www.python.org/) | The language the app is written in |
| [Streamlit](https://streamlit.io/) | Turns the Python file into a web page |
| [deep-translator](https://pypi.org/project/deep-translator/) | Sends text to Google Translate |
| [gTTS](https://pypi.org/project/gTTS/) | Makes speech from text |

## Project files

```text
Polyglot-Engine/
├── translator_app.py   # The whole app
├── requirements.txt    # Exact package versions
├── docs/screenshot.png # The picture at the top of this page
├── LICENSE
└── README.md
```

## Ideas for what to build next

- Make the voice match the target language.
- Detect the source language automatically.
- Add more languages.
- Add a button to download the audio file.

## License

Polyglot Engine is released under the [MIT License](LICENSE).
