# Contributing

*Version française plus bas.*

## The one rule: write it yourself

- Your answer is in your own words. No text from ChatGPT, Claude, Gemini,
  Copilot or any other AI, not even reworded, and no machine translation.
- Read whatever you like to check your facts (RFCs, man pages, official
  docs, Wikipedia), then close it and write in your own words. Do not paste
  text from them.
- A wrong answer is worse than none. If you are not sure of something, leave
  it out.

## Answer a question

1. Pick a question in [`questions/`](questions). You can answer one that
   already has answers: several good answers help Vint.
2. Create `answers/<question id>/<your GitHub login>.md`:

   ```markdown
   ---
   question: transport-06
   author: your-login
   lang: fr
   written-by-me: yes
   ---
   Your answer, in Markdown.
   ```

3. Write in the question's language (`lang`), between 200 and 5,000
   characters. Short paragraphs, lists, `commands` in backticks. Explain it
   the way you would to a colleague: what it is, how it works, a concrete
   example, and the trap or the security angle when there is one. Name the
   RFC when there is one.
4. Commit with a sign-off: `git commit -s -m "Answer transport-06"`. On
   github.com, the web editor adds it for you.
5. Open a pull request. A check verifies the format, and a maintainer reads
   the answer.

## Ask a new question

Add `questions/<topic>-<next number>.yaml`, for example
`questions/transport-13.yaml`:

```yaml
id: transport-13
lang: fr
topic: transport
question: La question, telle qu'on la poserait.
variants:
- une autre façon de la poser
```

Topics: `basics`, `transport`, `routing-dns`, `crypto`, `security`,
`radio`, `access-control`. Questions in English are welcome (`lang: en`).
Answer it in the same pull request if you can.

## Sign-off and license

The `Signed-off-by` line certifies the
[Developer Certificate of Origin](https://developercertificate.org): you
wrote the contribution and have the right to submit it. Your contribution is
published under [CC BY 4.0](LICENSE), and you are credited when Vint uses it.

---

# Contribuer

## La seule règle : l'écrire soi-même

- Votre réponse est écrite avec vos propres mots. Aucun texte venant de
  ChatGPT, Claude, Gemini, Copilot ou d'une autre IA, même reformulé, et pas
  de traduction automatique.
- Lisez ce que vous voulez pour vérifier (RFC, pages de manuel, documentation
  officielle, Wikipédia), puis fermez-le et écrivez avec vos mots. Ne
  recopiez pas.
- Une réponse fausse est pire que pas de réponse. Dans le doute, laissez de
  côté.

## Répondre à une question

1. Choisissez une question dans [`questions/`](questions). Vous pouvez
   répondre à une question qui a déjà des réponses : plusieurs bonnes
   réponses aident Vint.
2. Créez `answers/<id de la question>/<votre identifiant GitHub>.md` avec
   l'en-tête ci-dessus (`question`, `author`, `lang`, `written-by-me: yes`),
   puis votre réponse.
3. Écrivez dans la langue de la question, entre 200 et 5 000 caractères.
   Expliquez comme à un collègue : ce que c'est, comment ça marche, un
   exemple concret, et le piège ou l'enjeu de sécurité s'il y en a un.
   Citez la RFC quand il y en a une.
4. Signez votre commit : `git commit -s -m "Réponse à transport-06"`. Sur
   github.com, l'éditeur web le fait pour vous.
5. Ouvrez une pull request. Une vérification contrôle le format, et un
   mainteneur relit la réponse.

## Proposer une question

Ajoutez `questions/<sujet>-<numéro suivant>.yaml` sur le modèle ci-dessus,
et répondez-y dans la même pull request si vous pouvez.

## Signature et licence

La ligne `Signed-off-by` certifie le
[Developer Certificate of Origin](https://developercertificate.org) : vous
avez écrit la contribution et vous avez le droit de la soumettre. Elle est
publiée sous [CC BY 4.0](LICENSE), et vous êtes crédité quand Vint
l'utilise.
