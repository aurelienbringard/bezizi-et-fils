# -*- coding: utf-8 -*-
import json

CATS = [
    ("huile", "L'huile &amp; la qualité"),
    ("famille", "Notre famille &amp; le savoir-faire"),
    ("conservation", "Conservation &amp; utilisation"),
    ("commandes", "Commandes &amp; livraison"),
    ("abonnements", "Abonnements &amp; Adopte un olivier"),
    ("cadeaux", "Cadeaux &amp; professionnels"),
    ("paiement", "Paiement &amp; retours"),
]

QA = [
("huile", "premiere-pression", "Que signifie « première pression à froid » ?",
 "Nos olives passent une seule fois sous la meule de pierre : c'est la première, et la seule, extraction. La pâte n'est jamais chauffée et reste sous 27 °C, seuil de l'extraction à froid. Ce geste préserve les arômes et les polyphénols du fruit. Ainsi tombe encore la première goutte."),
("huile", "vierge-extra", "Qu'est-ce qu'une huile d'olive vierge extra ?",
 "Vierge extra désigne le grade le plus élevé de l'huile d'olive : une extraction uniquement mécanique, sans défaut organoleptique, et une acidité très basse. C'est le niveau que nous visons, sans compromis. Les analyses de chaque lot seront publiées, lorsqu'elles seront disponibles, sur la page Traçabilité."),
("huile", "acidite", "Quelle est l'acidité de votre huile ?",
 "Nous visons une acidité très basse, inférieure à 0,3 %, bien en deçà du seuil de la catégorie vierge extra. Il s'agit d'un objectif, non encore certifié par un laboratoire. Dès que les analyses de lot existeront, elles figureront sur la fiche de traçabilité de chaque bouteille."),
("huile", "polyphenols", "Pourquoi parle-t-on de polyphénols ?",
 "Les polyphénols sont des composés naturellement présents dans l'olive. Ils donnent à l'huile son amertume, son piquant, et une part de son caractère. La cueillette précoce et la première pression à froid aident à les préserver. Nous n'affichons pas encore de chiffres : ils seront publiés lot par lot, une fois mesurés."),
("huile", "non-filtree", "Qu'est-ce que l'huile non filtrée ?",
 "C'est l'huile telle qu'elle quitte la meule, encore voilée, dense, vibrante. Nous la mettons en bouteille uniquement juste après le pressage, quelques jours par an. Elle se goûte dans les mois qui suivent. Quand la cuvée est épuisée, il n'y en a plus jusqu'à la récolte suivante."),
("huile", "depot", "Pourquoi un dépôt au fond de la bouteille ?",
 "Un léger dépôt, surtout dans la Non Filtrée, est naturel. Ce sont de fines particules de fruit, non un défaut. Inclinez doucement la bouteille, ou laissez-la reposer si vous préférez une huile plus limpide. Cela ne change rien à la qualité."),
("huile", "gout-poivre", "Pourquoi un goût poivré ou piquant ?",
 "Le piquant en fond de gorge, surtout sur la Récolte Précoce, est le fruit encore vivant. Ce n'est pas un défaut. Il dit l'olive verte, la meule, et la richesse en polyphénols. Si vous cherchez une huile plus ronde, la Récolte de Saison est là pour cela."),
("huile", "couleur", "Pourquoi cette couleur vert d'or ?",
 "Notre huile a souvent cette couleur vert d'or, presque lumineuse, typique d'une cueillette précoce. La couleur raconte le fruit et la saison. Elle n'est pas, à elle seule, un critère légal de qualité. C'est le goût, et bientôt les analyses de lot, qui disent le reste."),
("huile", "quelle-cuvee", "Quelle cuvée choisir ?",
 "La Récolte Précoce pour l'intensité et le poivre. La Récolte de Saison pour tous les jours, ronde et soyeuse. La Non Filtrée pour l'expérience brute, seulement juste après le pressage. La Cuvée Familiale, numérotée, pour offrir ou pour une grande table."),
("famille", "ouezzane", "Où est produite votre huile ?",
 "À Ouezzane, au pied du Pré-Rif, au Maroc. C'est un terroir oléicole ancien, réputé, notamment pour la Picholine marocaine. Nos arbres poussent à flanc de colline, loin de toute logique industrielle. La famille y presse depuis quatre générations."),
("famille", "meule", "Pourquoi une meule de pierre ?",
 "Deux roues de granit écrasent lentement l'olive entière, sans l'échauffer. La meule de la famille a été installée en 1958. Elle n'a jamais été remplacée. C'est ce bruit sourd, ce geste lent, qui donne à l'huile sa texture et sa fraîcheur."),
("famille", "recolte-main", "Comment se fait la récolte ?",
 "À la main, à l'aube, à maturité choisie, olive après olive. Le fruit est déposé dans de petites caisses ajourées, pour ne pas être meurtri, puis pressé dans les heures qui suivent. Rien n'est battu en masse. Rien n'attend."),
("famille", "petites-quantites", "Pourquoi si peu de bouteilles ?",
 "Parce que nous pressons uniquement nos propres arbres, à la main et à la pierre. Quelques centaines de bouteilles par récolte, puis plus rien jusqu'à l'année suivante. Nous préférons manquer d'huile que manquer de qualité."),
("famille", "sans-intermediaire", "Que signifie « sans intermédiaire » ?",
 "Aucun négociant, aucune coopérative, aucun distributeur. L'huile passe du pressoir à votre porte. De nos mains aux vôtres. Rien entre les deux."),
("conservation", "duree", "Combien de temps se conserve l'huile ?",
 "Comme toute grande huile, elle se goûte au plus juste dans les mois qui suivent le pressage. La date de récolte et de mise en bouteille figurera sur chaque lot, via le QR de traçabilité. Une fois ouverte, refermez bien et dégustez-la sans trop attendre."),
("conservation", "lumiere-chaleur", "Comment bien la conserver ?",
 "À l'abri de la lumière et de la chaleur, bouchon bien fermé, loin du four et d'une fenêtre en plein soleil. Notre verre noir mat protège déjà l'huile de la lumière. Une armoire fraîche et sombre est l'endroit idéal."),
("conservation", "cuisson", "Peut-on cuisiner avec votre huile ?",
 "Elle se révèle surtout crue : un filet sur une tomate, un poisson, un pain. On peut aussi l'utiliser pour une cuisson douce, ou en fin de cuisson, afin qu'elle garde ses arômes. Un feu très vif lui fera perdre une partie de ce que la meule a préservé."),
("conservation", "figeage", "Pourquoi l'huile fige-t-elle au froid ?",
 "Au froid, l'huile d'olive peut se troubler, puis figer. C'est naturel, ce n'est pas un défaut, et cela ne dit rien contre sa qualité. Laissez-la simplement revenir à la température de la pièce. Elle retrouvera alors sa fluidité et son parfum."),
("commandes", "pays", "Dans quels pays livrez-vous ?",
 "Nous prévoyons d'abord une livraison en France et en Europe, dès l'ouverture des précommandes. Les pays précis, ainsi que les conditions pour le reste du monde, seront confirmés à ce moment-là. Écrivez-nous si vous souhaitez être prévenu."),
("commandes", "delais", "Quels sont les délais de livraison ?",
 "Les délais seront précisés à l'ouverture des précommandes. Ils dépendront de la récolte, du pressage et du transporteur. Nous viserons une expédition soignée plutôt qu'une course. Chaque commande partira avec un suivi, dès que ce service sera en place."),
("commandes", "frais-port", "Quels sont les frais de port ?",
 "Les frais de port, indicatifs, seront affichés avant le paiement, selon le pays et le format. Nous chercherons à les maintenir raisonnables, surtout pour l'abonnement. Rien n'est encore figé : ces montants restent à confirmer."),
("commandes", "emballage", "Comment l'huile est-elle emballée ?",
 "Chaque bouteille de verre sera protégée pour le voyage : calage, carton rigide, attention particulière au col et au verre noir mat. Nous détaillerons l'emballage définitif à l'ouverture des précommandes. L'huile doit arriver comme elle est partie : intacte."),
("commandes", "suivi", "Comment suivre ma commande ?",
 "Dès que les expéditions commenceront, un suivi sera envoyé par e-mail, avec un lien transporteur. En attendant, les demandes se font par message : nous vous tiendrons informé à chaque étape. Pour toute question, écrivez-nous directement."),
("abonnements", "abonnement-recolte", "Comment fonctionne l'Abonnement Récolte ?",
 "Une bouteille livrée tous les un, deux ou trois mois, au rythme que vous choisissez. Vous suivez les saisons de la famille, avec un accès prioritaire à chaque récolte, y compris à la Non Filtrée. Le tarif annoncé est indicatif, réservé aux abonnés."),
("abonnements", "pause", "Peut-on mettre en pause ou résilier ?",
 "Oui. L'abonnement pourra être mis en pause ou arrêté, simplement, à tout moment. Les modalités précises seront confirmées à l'ouverture des préinscriptions. Il s'agit d'une relation, pas d'un engagement obscur."),
("abonnements", "adopte", "Qu'est-ce qu'Adopte un olivier ?",
 "Pendant un an, un olivier de nos terres porte votre nom. Vous recevez un certificat, des nouvelles de la récolte et du pressage, puis l'huile de « votre » arbre, en fin de saison. Vous n'achetez plus seulement une bouteille : vous entrez dans la famille."),
("abonnements", "cadeau-abo", "Peut-on offrir un abonnement ou un olivier ?",
 "Oui. L'Abonnement Récolte comme Adopte un olivier se prêtent au cadeau. Nous prévoirons un écrin et un mot de la famille, à confirmer à l'ouverture des précommandes. Indiquez-nous, en nous écrivant, s'il s'agit d'un présent."),
("cadeaux", "coffrets", "Proposez-vous des coffrets cadeaux ?",
 "Oui. Un coffret découverte (trois bouteilles de 25 cl) et un coffret prestige sont prévus, à des prix indicatifs. La Cuvée Familiale, numérotée, se prête aussi à l'offrir. Les stocks seront forcément limités : une récolte ne se recommence pas."),
("cadeaux", "professionnels", "Travaillez-vous avec les restaurants et les épiceries fines ?",
 "Oui. Restaurants, épiceries fines, hôtels : nous réservons une allocation sur chaque récolte, en 50 cl et en 3 L, livrée directement, sans intermédiaire. Écrivez-nous depuis la page Professionnels. Nous revenons avec les conditions de la prochaine récolte."),
("cadeaux", "visite", "Peut-on visiter le pressoir ?",
 "Le pressoir reste une maison. Une visite n'est pas organisée comme un lieu public, mais la famille peut, selon la saison et le travail de la récolte, vous recevoir. Écrivez-nous : nous vous dirons ce qui est possible."),
("paiement", "paiement", "Quels moyens de paiement acceptez-vous ?",
 "Les moyens de paiement seront précisés à l'ouverture des précommandes (carte, et d'éventuels autres modes selon le prestataire retenu). Rien n'est encore figé. En attendant, les demandes se font par e-mail, sans paiement en ligne."),
("paiement", "retours", "Puis-je retourner ou échanger une bouteille ?",
 "Les conditions de retour et d'échange seront précisées à l'ouverture des précommandes, dans le respect du droit applicable. Une bouteille ouverte, pour des raisons de qualité et de conservation, pourra être traitée au cas par cas. Écrivez-nous : nous chercherons toujours une solution juste."),
("paiement", "precommandes", "Quand pourrai-je commander ?",
 "Le site est en préparation. Les précommandes et préinscriptions — collection, abonnement, Adopte un olivier — ouvriront bientôt. Laissez-nous un message : nous vous préviendrons les premiers."),
]

assert 28 <= len(QA) <= 35, len(QA)

def build_faq():
    chips = ['<button type="button" class="chip is-on" data-cat="all" aria-pressed="true">Toutes</button>']
    for cid, label in CATS:
        chips.append(f'<button type="button" class="chip" data-cat="{cid}" aria-pressed="false">{label}</button>')
    sections = []
    for cid, label in CATS:
        items = []
        for cat, slug, q, a in QA:
            if cat != cid:
                continue
            items.append(
                f'<div class="faq-item" id="{slug}" data-cat="{cat}">'
                f'<h3 class="faq-h"><button type="button" class="faq-btn" aria-expanded="false" aria-controls="a-{slug}" id="q-{slug}">'
                f'<span class="faq-q">{q}</span><span class="faq-ico" aria-hidden="true"></span></button></h3>'
                f'<div class="faq-panel" id="a-{slug}" role="region" aria-labelledby="q-{slug}">'
                f'<div class="faq-inner"><p>{a}</p></div></div></div>'
            )
        sections.append(f'<section class="faq-cat" data-cat="{cid}" aria-labelledby="cat-{cid}"><h2 class="faq-cat-title" id="cat-{cid}">{label}</h2>{"".join(items)}</section>')
    schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for _c, _s, q, a in QA
        ],
    }
    ld = json.dumps(schema, ensure_ascii=False, separators=(",", ":"))
    body = f'''
<script type="application/ld+json">{ld}</script>
<section class="page-hero faq-hero"><p class="eyebrow rv">FAQ</p><h1 class="pagehead rv d1">Vos questions,<br><em>sans détour.</em></h1><p class="lead rv d2">L'huile, la meule, la livraison, les abonnements. Si la réponse n'est pas ici, écrivez-nous : la famille répond elle-même.</p></section>
<div class="faq-bar"><div class="wrap"><label class="faq-search-label" for="faq-search"><span class="sr-only">Rechercher une question</span><input type="search" id="faq-search" placeholder="Rechercher une question…" autocomplete="off" enterkeyhint="search"></label><div class="chips" role="group" aria-label="Filtrer par thème">{"".join(chips)}</div></div></div>
<section class="faq-wrap"><div class="wrap" id="faq-list">{"".join(sections)}</div>
<div class="faq-empty" id="faq-empty" hidden><p>Aucun résultat pour cette recherche.</p><a class="btn" href="contact.html">Nous écrire</a></div></section>
<section class="center" style="padding-top:2rem"><div class="narrow"><p class="eyebrow rv">Vous ne trouvez pas ?</p><h2 class="rv d1">Écrivons-nous<br><em>directement.</em></h2><p class="lead rv d2">Une question de goût, une précommande, une visite du pressoir. La famille répond elle-même.</p><p class="rv d3"><a class="btn" href="mailto:contact@bezizi-et-fils.example">contact@bezizi-et-fils.example</a></p></div></section>
'''
    title = "FAQ"
    desc = "Questions fréquentes sur l'huile d'olive Bezizi & Fils : première pression à froid, conservation, livraison, abonnements et Adopte un olivier."
    return title, desc, body
