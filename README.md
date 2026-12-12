# vint-data

Questions about networks and security, answered by people, for **Vint**:
the offline assistant of [tcpcat](https://github.com/NycolazSec/tcpcat).

Vint is a small language model trained from scratch, on a laptop, from the
RFCs and Wikipedia. It learns to explain networks and security from this
repository: each question is a prompt, and **Vint learns to write the
answers people contribute here.** That is why every answer must be written
by a person, not by an AI.

## What is here

| Path | What it is |
|---|---|
| `questions/<id>.yaml` | a question, the other ways people ask it (`variants`), its topic and language |
| `answers/<id>/<github-login>.md` | one person's answer to that question; several people can answer the same one |
| `tools/check.py` | checks the format; runs on every pull request |

The first 66 questions, in French, were drafted with the help of an AI
assistant. They are only prompts: Vint does not learn to write them. The
answers are what it learns, so they must be human.

Vint will be published once enough questions have good answers. Everyone
whose answer is used is credited.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md). In short:

1. Pick a question in [`questions/`](questions).
2. Write `answers/<question id>/<your GitHub login>.md`, in your own words.
3. Commit with a sign-off (`git commit -s`) and open a pull request.

How many questions have an answer:

```bash
python3 tools/check.py --stats
```

## License

Questions and answers: [CC BY 4.0](LICENSE). `tools/`:
[AGPL-3.0-only](tools/LICENSE).

---

## En français

Des questions sur les réseaux et la sécurité, avec des réponses écrites par
des humains, pour **Vint**, l'assistant hors ligne de
[tcpcat](https://github.com/NycolazSec/tcpcat). Vint apprend à écrire les
réponses de ce dépôt : chaque réponse doit donc être écrite par une
personne, pas par une IA.

Pour contribuer : choisissez une question dans [`questions/`](questions),
écrivez votre réponse dans `answers/<id de la question>/<votre identifiant GitHub>.md`
avec vos propres mots, signez votre commit (`git commit -s`) et ouvrez une
pull request. Tout est expliqué dans [CONTRIBUTING.md](CONTRIBUTING.md).
