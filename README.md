# Cap Révisions
Application de révisions du CP à la terminale : fiches prêtes par classe et par matière, quiz, date d'examen, suivi des progrès et compte par e-mail.

## Organisation

- À la racine : le site publié (`index.html`, `programme.json`, `config.js`, `supabase.js`).
- `source/contenu/` : les fiches, une par ligne : `question | bonne réponse | fausse | fausse | fausse`.
- `source/index.html` : l'application.
- `supabase/` : la table et ses règles d'accès. Chaque compte ne voit que ses propres fiches.

Après un changement dans `source/`, lancer :

```sh
python3 source/construire.py
python3 source/faire-site.py
```

`supabase.js` est la bibliothèque [supabase-js](https://github.com/supabase/supabase-js), sous licence MIT.
