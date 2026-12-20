# Parrot Quest

Registro de prática de idiomas pelo método **APA — Adquirir → Praticar → Ajustar**.

A ideia nasceu de uma rotina real de conversação em inglês, espanhol, francês e
italiano: cada sessão tem um tema e frases-modelo; o aluno pratica falando;
as correções viram **pontos travados** numa fila de reteste, até saírem limpos.
Como um papagaio: repetir, ajustar, repetir — até virar fala.

## O que o app faz

- Registra sessões de prática por idioma (data, tema, frases-modelo, ajuste)
- Mantém a fila de reteste dos pontos travados (palavra ou frase que não saiu)
- Marca ponto como corrigido quando ele sai limpo no reteste
- Mostra a grade semanal de aulas e a próxima sessão de cada idioma

## Stack

- Python + Django
- SQLite (desenvolvimento)
- Templates Django (sem framework JS no MVP)

## Como rodar

```bash
python -m venv .venv
# Windows (CMD): .venv\Scripts\activate
# Linux/macOS:   source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Roadmap

Ver [docs/ROADMAP.md](docs/ROADMAP.md).
