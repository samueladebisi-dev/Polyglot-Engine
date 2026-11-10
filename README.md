# Polyglot Engine
### A Multilingual Translation and Speech Synthesis System

**Polyglot Engine** is a Python-based multilingual language processing application designed to facilitate cross-lingual communication through automated text translation and speech synthesis.

The system integrates translation services with text-to-speech capabilities, providing a unified interface for transforming written content between languages and generating corresponding speech output.

Built around Python, Streamlit, deep-translator, and Google Text-to-Speech (gTTS), Polyglot Engine combines language translation and speech generation within a single application workflow.

---

## Core Capabilities

- **Multilingual Translation:** Translates text between multiple supported languages through integrated translation services.
- **Speech Synthesis:** Converts translated text into speech using text-to-speech technology.
- **Interactive Processing Interface:** Provides an accessible interface for submitting text, selecting languages, and accessing translation results.
- **Integrated Language Workflow:** Combines translation and audio generation into a unified application experience.

## System Architecture

Polyglot Engine brings together three primary application layers:

| Component | Responsibility | Technology |
|---|---|---|
| Presentation Layer | User interaction and application interface | Streamlit |
| Translation Layer | Cross-language text translation | deep-translator |
| Speech Generation Layer | Text-to-speech conversion | gTTS |

### Processing Workflow

The application follows a translation-to-speech processing workflow:

1. **Input Acquisition:** Receives the source text and selected language configuration.
2. **Translation Processing:** Passes the text to the translation backend for conversion into the target language.
3. **Result Generation:** Returns the translated text to the application interface.
4. **Speech Synthesis:** Processes the translated text through the speech generation component to produce audio output.

```mermaid
flowchart TD
    A[User Input] --> B[Streamlit Interface]
    B --> C[Translation Processing]
    C --> D[Translation Backend]
    D --> E[Translated Text]
    E --> F[Speech Synthesis]
    F --> G[gTTS]
    G --> H[Audio Output]
```

## Technology Stack

| Technology | Application |
|---|---|
| Python | Core application development |
| Streamlit | Interactive application interface |
| deep-translator | Translation service integration |
| gTTS | Speech synthesis and audio generation |

## Getting Started

### Prerequisites

- Python 3.8 or later
- pip package manager
- Internet connectivity for the integrated translation and speech services

### Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate into the project directory:

```bash
cd Polyglot-Engine
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### Launch the Application

Start the Streamlit application:

```bash
streamlit run translator_app.py
```

Once launched, Streamlit will provide a local application URL through which the interface can be accessed.

## Technical Considerations

- Translation availability and output quality depend on the configured translation provider.
- Language availability may vary across the integrated translation and speech services.
- Translation and speech synthesis require connectivity to their respective external services.
- The application currently relies on integrated third-party services rather than independently trained translation or speech models.

## Project Scope

Polyglot Engine brings together multilingual text translation and speech synthesis in a single Python application.

Its architecture provides a foundation for exploring language-processing workflows and can be extended with additional capabilities, including language detection, translation evaluation, multilingual document processing, and more advanced speech-generation systems.

---

**Project:** Polyglot Engine  
**Category:** Language Technology / Natural Language Processing  
**Language:** Python  
**Interface:** Streamlit
