# (spoken, caption, scene)
EP1 = [
("Tout le monde se moquait de ce petit kiwi. Personne ne savait qu'un jour, il deviendrait champion du monde.", "Tout le monde se moquait de ce petit kiwi. Personne ne savait qu'un jour… il deviendrait champion du monde.", "hook"),
("Lui, c'est Kiwan. Un kiwi tout petit, tout poilu, qui n'a qu'un rêve : devenir coureur cycliste.", None, "kiwan_intro"),
("Son seul trésor ? Le vieux vélo rouillé de son grand-père.", None, "old_bike"),
("Ce matin, c'est son premier jour au Vélo Club de Fruitvile. Et il a le trac.", "Ce matin, c'est son premier jour au Vélo Club de Fruitville. Et il a le trac.", "club_arrive"),
("Là-bas, il y a Rico. L'ananas star du club, avec son vélo en carbone à dix mille euros.", "Là-bas, il y a Rico. L'ananas star du club, avec son vélo en carbone à 10 000 €.", "rico_intro"),
("Et ses deux meilleurs potes : Banano la banane, et Pastek la pastèque.", "Et ses deux potes : Banano la banane et Pastek la pastèque.", "gang"),
("Rico le regarde de haut. Hé, le kiwi ! T'as trouvé ton vélo à la déchetterie ?", "Rico le regarde de haut : « Hé, le kiwi ! T'as trouvé ton vélo à la déchetterie ? »", "mock"),
("Tout le monde éclate de rire. Kiwan baisse les yeux.", None, "laugh"),
("Et quand il a le dos tourné, Pastek pousse son vélo, droit dans une flaque de boue.", "Et quand il a le dos tourné, Pastek pousse son vélo… droit dans une flaque de boue.", "puddle"),
("Pas grave. Kiwan essuie sa selle, et part pour la sortie du club.", None, "ride_start"),
("Mais dans la première côte, ses jambes brûlent. Les autres le lâchent, un par un.", None, "climb"),
("Il finit dernier. Très loin derrière. Tout seul.", None, "alone"),
("À l'arrivée, Rico l'attend. Rentre chez toi, Kiwi poilu. Le vélo, c'est pas pour toi.", "À l'arrivée, Rico l'attend : « Rentre chez toi, Kiwi-poilu. Le vélo, c'est pas pour toi. »", "finish_mock"),
("Ce soir-là, Kiwan a envie de tout arrêter.", None, "night_sad"),
("Mais ce qu'il ne sait pas, c'est que quelqu'un l'a regardé rouler toute la journée.", "Mais ce qu'il ne sait pas… c'est que quelqu'un l'a regardé rouler toute la journée.", "shadow_fig"),
("Un vieux fruit, qui a déjà porté le maillot arc-en-ciel. Suite dans l'épisode deux !", "Un vieux fruit… qui a déjà porté le maillot arc-en-ciel. Suite dans l'épisode 2 !", "teaser"),
]
PARTS = {1: [(a, b or a, c) for a, b, c in EP1]}

EP2 = [
("La pire journée de sa vie ? Elle a été filmée. Et tout le monde l'a vue.", None, "phone_hook"),
("Hier, Kiwan a fini dernier de sa première sortie au club. Humilié.", None, "alone"),
("Mais ce qu'il ne savait pas, c'est que Banano avait tout filmé.", None, "banana_filming"),
("Sa chute dans la côte, la boue sur son vélo, ses larmes à l'arrivée.", None, "phone_montage"),
("Le soir même, la vidéo est en ligne. Son titre : Kiwi poilu, le pire cycliste du monde.", "Le soir même, la vidéo est en ligne. Son titre : « Kiwi-poilu, le pire cycliste du monde ».", "video_title"),
("Mille vues. Dix mille. Cinquante mille.", "1 000 vues. 10 000. 50 000.", "views_counter"),
("Le lendemain au lycée, tout le monde le regarde.", None, "school_hall"),
("Dans le couloir, on l'imite en train de pleurer. On l'appelle Kiwi poilu.", "Dans le couloir, on l'imite en train de pleurer. On l'appelle Kiwi-poilu.", "school_mock"),
("Sur son téléphone, les commentaires méchants s'enchaînent.", None, "comments"),
("Kiwan coupe son téléphone. Il ne veut plus sortir de sa chambre.", None, "room_hide"),
("Il range son casque au fond du placard. Le vélo de son grand-père prend la poussière.", None, "closet"),
("Trois jours passent. Il ne répond à personne.", None, "days"),
("Puis, un soir, on frappe à la porte. Toc. Toc. Toc.", None, "door_knock"),
("Kiwan ouvre. Devant lui, un vieux fruit violet, avec une moustache blanche et une casquette d'un autre temps.", None, "fig_door"),
("Le vieux le regarde et lui dit : j'ai vu ta vidéo. Tu es tombé. Mais tu t'es relevé. Et ça, petit, c'est ce que font les champions.", "Le vieux le regarde et lui dit : « J'ai vu ta vidéo. Tu es tombé. Mais tu t'es relevé. Et ça, petit, c'est ce que font les champions. »", "fig_talk"),
("Qui est ce vieux fruit ? Et pourquoi s'intéresse-t-il à Kiwan ? Suite dans l'épisode trois !", "Qui est ce vieux fruit ? Et pourquoi s'intéresse-t-il à Kiwan ? Suite dans l'épisode 3 !", "teaser"),
]
PARTS[2] = [(a, b or a, c) for a, b, c in EP2]

EP3 = [
("Ce vieux fruit cache un secret. Et il va changer la vie de Kiwan.", None, "fig_mystery"),
("Papi Figue s'assoit, et sort une vieille photo de sa poche.", None, "fig_photo"),
("Dessus, un jeune fruit violet, debout sur la plus haute marche d'un podium.", None, "old_photo"),
("Il porte un maillot blanc, avec des bandes de toutes les couleurs. Le maillot arc-en-ciel.", None, "old_photo_zoom"),
("Kiwan n'en revient pas. C'est vous ? Champion du monde ?", "Kiwan n'en revient pas : « C'est vous ? Champion du monde ? »", "kiwi_shock"),
("Il y a quarante ans. Et plus personne ne s'en souvient.", "Il y a 40 ans. Et plus personne ne s'en souvient.", "fig_sad"),
("Puis il pose sa main sur l'épaule de Kiwan. Je peux t'entraîner. Mais à une condition.", "Puis il pose sa main sur l'épaule de Kiwan : « Je peux t'entraîner. Mais à une condition. »", "fig_hand"),
("Tu ne dois jamais abandonner une sortie. Jamais. Même si tu finis dernier.", "« Tu ne dois jamais abandonner une sortie. Jamais. Même si tu finis dernier. »", "fig_rule"),
("Kiwan regarde le vieux vélo de son grand-père, couvert de poussière.", None, "closet"),
("Il souffle dessus. Et il sourit, pour la première fois depuis des jours.", None, "dust_blow"),
("D'accord. J'accepte.", "« D'accord. J'accepte. »", "handshake"),
("Première mission : retourner à la sortie du club samedi. Et montrer à Rico qu'il n'a pas peur.", None, "mission"),
("Mais Kiwan ne sait pas encore que quelqu'un prépare un sale coup.", None, "pliers_shadow"),
("Que va-t-il se passer samedi ? Suite dans l'épisode quatre !", "Que va-t-il se passer samedi ? Suite dans l'épisode 4 !", "teaser"),
]
EP4 = [
("Samedi matin. Kiwan revient au club. Et cette fois, il ne baissera pas les yeux.", None, "club_return"),
("Rico ricane. Regardez qui revient ! Kiwi poilu !", "Rico ricane : « Regardez qui revient ! Kiwi-poilu ! »", "rico_return"),
("Kiwan ne répond pas. Il monte sur son vélo, et part avec le groupe.", None, "ride_start"),
("Dans la montée, il s'accroche. Il souffre, mais il ne lâche rien.", None, "climb_hold"),
("Au sommet, il est toujours là. Rico n'en revient pas.", None, "summit"),
("Puis vient la grande descente. Kiwan prend de la vitesse.", None, "descent"),
("Il serre les freins. Rien. Il serre plus fort. Toujours rien !", None, "brake_fail"),
("Le virage arrive. Trop vite. Beaucoup trop vite.", None, "turn"),
("Kiwan saute dans l'herbe, juste avant le ravin.", None, "crash"),
("Il se relève. Couvert d'égratignures, mais vivant.", None, "scratched"),
("Au garage du village, une jeune fraise examine son vélo. Elle s'appelle Lila.", None, "lila_intro"),
("Elle lui montre le câble de frein. Coupé net. Avec une pince.", None, "cable_closeup"),
("Ce n'est pas un accident, Kiwan. Quelqu'un veut que tu arrêtes.", "« Ce n'est pas un accident, Kiwan. Quelqu'un veut que tu arrêtes. »", "lila_warn"),
("Kiwan serre les poings. Et dans sa tête, un seul nom.", None, "kiwi_fists"),
("Qui a coupé le câble ? Suite dans l'épisode cinq !", "Qui a coupé le câble ? Suite dans l'épisode 5 !", "teaser"),
]
PARTS[3] = [(a, b or a, c) for a, b, c in EP3]
PARTS[4] = [(a, b or a, c) for a, b, c in EP4]

EP5 = [
("Cinq heures du matin. Il fait nuit noire. Et le réveil de Kiwan sonne déjà.", "5 heures du matin. Il fait nuit noire. Et le réveil de Kiwan sonne déjà.", "alarm_5am"),
("La dernière fois, Lila a découvert que quelqu'un avait coupé ses freins.", None, "lila_warn"),
("Mais Kiwan a pris une décision : il ne lâchera rien.", None, "kiwi_fists"),
("Papi Figue l'attend au pied du col du Pépin, un chrono à la main.", None, "pepin_start"),
("Programme du jour : dix montées du col. Pas une de moins.", "Programme du jour : 10 montées du col. Pas une de moins.", "ten_climbs"),
("Première montée. Deuxième. Troisième. Ses jambes brûlent déjà.", "Première montée. Deuxième. Troisième. Ses jambes brûlent déjà.", "pepin_climb_a"),
("Quatrième. Cinquième. Sixième. Et là, son ventre lâche.", "Quatrième. Cinquième. Sixième… Et là, son ventre lâche.", "pepin_climb_b"),
("Kiwan s'arrête au bord de la route, et il vomit tout son petit déjeuner.", None, "sick"),
("Papi Figue ne crie pas. Il lui tend juste sa gourde.", None, "fig_bottle"),
("Tu te souviens de la règle ? On n'abandonne jamais.", "« Tu te souviens de la règle ? On n'abandonne jamais. »", "fig_rule"),
("Alors Kiwan remonte sur son vélo. Septième. Huitième. Neuvième.", "Alors Kiwan remonte sur son vélo. Septième. Huitième. Neuvième.", "pepin_climb_c"),
("Dixième montée ! Il arrive au sommet, à bout de forces. Mais il l'a fait !", "Dixième montée ! Il arrive au sommet, à bout de forces. Mais il l'a fait !", "pepin_top"),
("Au garage, Lila l'attend avec une surprise.", None, "lila_build"),
("Un vélo remonté avec des pièces de récup. Un vieux cadre, deux roues, et beaucoup d'amour.", None, "new_bike"),
("Pour la première fois, Kiwan a un vrai vélo de course.", None, "new_bike_kiwi"),
("Mais Papi Figue a encore quelque chose pour lui. Un dossard.", None, "dossard"),
("La course de Fruitville, c'est dans trois semaines. Kiwan sera-t-il prêt ? Suite dans l'épisode six !", "La course de Fruitville, c'est dans 3 semaines. Kiwan sera-t-il prêt ? Suite dans l'épisode 6 !", "teaser"),
]
PARTS[5] = [(a, b or a, c) for a, b, c in EP5]

EP6 = [
("Trois cents coureurs. Une seule ligne d'arrivée. Et un petit kiwi qui n'a jamais couru de sa vie.", "300 coureurs. Une seule ligne d'arrivée. Et un petit kiwi qui n'a jamais couru de sa vie.", "race_hook"),
("Trois semaines plus tôt, Papi Figue lui a tendu un dossard. Le numéro quarante-sept.", "3 semaines plus tôt, Papi Figue lui a tendu un dossard. Le numéro 47.", "dossard"),
("Depuis, Kiwan s'entraîne tous les matins, sur le vélo fait maison de Lila.", None, "new_bike_kiwi"),
("Le jour de la course de Fruitville est arrivé. Pan ! Le départ est donné.", "Le jour de la course de Fruitville est arrivé. PAN ! Le départ est donné.", "race_start"),
("Kiwan se lance dans le peloton. Ça roule vite. Très vite.", None, "peloton_go"),
("Mais l'équipe de Rico l'a repéré. Devant, derrière, sur les côtés : ils l'enferment.", None, "boxed"),
("Kiwan veut sortir. Impossible. Un mur de vélos tout autour de lui.", None, "boxed"),
("Rico se retourne et ricane. Tu restes là, Kiwi poilu.", "Rico se retourne et ricane : « Tu restes là, Kiwi-poilu. »", "rico_sneer"),
("À deux kilomètres de l'arrivée, enfin, une ouverture ! Kiwan accélère.", "À 2 kilomètres de l'arrivée, enfin, une ouverture ! Kiwan accélère.", "km2"),
("Mais Pastek arrive à sa hauteur. Et d'un coup d'épaule, il le pousse.", None, "pastek_push"),
("Kiwan perd l'équilibre. Il tombe lourdement sur le bitume.", None, "crash"),
("Son genou saigne. Mais il se relève, et remonte sur son vélo.", None, "knee_up"),
("Il franchit la ligne, trente et unième. En boitant.", "Il franchit la ligne, 31e. En boitant.", "race_finish"),
("Dans la foule, Rico et sa bande éclatent de rire.", None, "laugh"),
("Kiwan baisse la tête. Alors Papi Figue s'approche, et lui dit doucement :", "Kiwan baisse la tête. Alors Papi Figue s'approche, et lui dit doucement :", "fig_approach"),
("Aujourd'hui, tu as perdu une course. Pas ta place.", "« Aujourd'hui, tu as perdu une course. Pas ta place. »", "fig_wisdom"),
("Mais sur internet, la vidéo de sa chute commence déjà à tourner. Suite dans l'épisode sept !", "Mais sur internet, la vidéo de sa chute commence déjà à tourner. Suite dans l'épisode 7 !", "teaser"),
]
PARTS[6] = [(a, b or a, c) for a, b, c in EP6]

EP7 = [
("Quatre cent douze commentaires. Et pas un seul gentil.", "412 commentaires. Et pas un seul gentil.", "notif_flood"),
("La dernière fois, Pastek a fait tomber Kiwan à deux kilomètres de l'arrivée.", "La dernière fois, Pastek a fait tomber Kiwan à 2 kilomètres de l'arrivée.", "pastek_push"),
("Et Banano a tout filmé. La chute, le genou en sang, les rires.", None, "banana_filming"),
("Le soir même, la vidéo tourne sur tous les téléphones du lycée.", None, "phone_montage"),
("Sous la vidéo, des centaines de messages méchants.", None, "comments"),
("Kiwan lit tout. Chaque message, comme un coup de poing.", None, "room_hide"),
("Il ne mange plus. Il ne dort plus. Il ne touche plus à son vélo.", None, "parents_worry"),
("Ses parents voient bien que quelque chose ne va pas.", None, "parents_worry"),
("Au garage, Lila le trouve assis dans un coin, les yeux rouges.", None, "lila_find"),
("Kiwan, tu n'es pas tout seul. Il faut en parler aux adultes.", "« Kiwan, tu n'es pas tout seul. Il faut en parler aux adultes. »", "lila_talk"),
("Alors le soir, Kiwan prend une grande inspiration. Et il raconte tout à ses parents.", None, "family_talk"),
("Sa mère le serre dans ses bras. Tu as bien fait de nous le dire.", "Sa mère le serre dans ses bras : « Tu as bien fait de nous le dire. »", "family_hug"),
("Le lendemain, ils vont voir Coach Melon, le responsable du club.", None, "coach_intro"),
("Coach Melon souffle dans son sifflet. Rico, dans mon bureau. Tout de suite !", "Coach Melon souffle dans son sifflet : « Rico, dans mon bureau. Tout de suite ! »", "coach_whistle"),
("Rico entre, les mains dans les poches.", None, "rico_office"),
("Le coach lui montre la vidéo. Et Rico sourit. Moi ? J'ai rien fait, coach.", "Le coach lui montre la vidéo. Et Rico sourit : « Moi ? J'ai rien fait, coach. »", "rico_deny"),
("Rico ment, et il le sait. Mais ce soir-là, Papi Figue a un secret à raconter. Suite dans l'épisode huit !", "Rico ment, et il le sait. Mais ce soir-là, Papi Figue a un secret à raconter. Suite dans l'épisode 8 !", "teaser"),
]
PARTS[7] = [(a, b or a, c) for a, b, c in EP7]
