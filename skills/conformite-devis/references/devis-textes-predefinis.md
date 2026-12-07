# Textes prédéfinis du modèle de devis

> Source unique de ce texte : `templates/fr/documents/devis-textes-predefinis.md`, recopié tel quel dans chaque skill qui
> s'en sert. Ne le modifie qu'à la source, jamais dans une copie.
> Pour une clinique en France seulement (décret n° 2026-1043, article D. 1152-9) : hors de France, ne le crée pas.

Un texte prédéfini s'enregistre dans la liste `template_texts` du modèle de devis (`name` + `content`). Il se choisit à la
création d'un devis et s'imprime à la place de l'élément `template_text` du modèle.

## Dérogation au délai de réflexion

Nom : « Dérogation au délai de réflexion »

Contenu :

```html
<p>À ma demande, cet acte s'inscrit dans une série d'actes de même nature à laquelle j'ai préalablement consenti, réalisés selon la même technique et par le même médecin. Je renonce au délai de réflexion de cinq jours prévu à l'article D. 1152-9 du code de la santé publique.</p>
```

À choisir en créant le devis, pour une séance d'une série d'actes déjà acceptée, et à la demande du patient seulement.
