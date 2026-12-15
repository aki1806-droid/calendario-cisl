# Piano di montaggio: (voce, gap, [inquadrature], sottotitolo, cartello)
# inquadratura: ("clip", nome) | ("pagina", file) ; il tempo della frase si divide tra le inquadrature
O=[
 ("o00",0.6,[("clip","copertina")],"Quest’anno, per le feste, la CISL FP di Padova Rovigo fa un regalo ai suoi iscritti.",("Buone feste","dalla CISL FP Padova Rovigo")),
 ("o01",0.5,[("pagina","p01-01.png")],"Il calendario dei diritti 2027. Sembra un calendario. Ma nasconde molto di più.",None),
 ("o02",0.4,[("clip","gennaio"),("clip","febbraio"),("clip","aprile"),("clip","maggio")],"Ogni mese, un diritto. Permessi, formazione, congedi, sicurezza, legge 104.",("12 mesi","12 diritti")),
 ("o03",0.5,[("clip","luglio"),("clip","agosto"),("clip","ottobre"),("clip","novembre")],"E poi carriera, riposo, ferie, studio, pensione, tutela contro le aggressioni, straordinario.",None),
 ("o04",0.5,[("clip","marzo"),("pagina","p02-02.png")],"Accanto a ogni mese c’è una pagina in più: «Diritti in scena». Una storia di lavoro, il numero da ricordare, i falsi miti smontati, e cosa fare, da subito.",("Diritti in scena","storia · numero · vero o falso · cosa fare")),
 ("o05",0.5,[("clip","settembre")],"Inquadra il QR code: parte il video del mese.",("Inquadra il QR","parte il video del mese")),
 ("o06",0.5,[("pagina","p26-26.png"),("pagina","p27-27.png")],"In fondo trovi il 2027 a colpo d’occhio, e i QR per contatti e sedi, i contratti, l’iscrizione e le convenzioni per gli iscritti.",None),
 ("o07",0.5,[("clip","dicembre")],"Te lo porta il tuo delegato CISL FP. Chiedilo.",("Te lo porta","il tuo delegato CISL FP")),
 ("o08",1.8,[("fine",None)],"I diritti si conoscono. E si difendono insieme. Buone feste dalla CISL FP.",None),
]
R=[
 ("r00",0.5,[("clip","copertina")],"Sembra un calendario. Invece è un regalo che lavora per te, tutto l’anno.",('Un regalo', 'per tutto l’anno')),
 ("r01",0.3,[("clip","gennaio"),("clip","aprile"),("clip","agosto")],"Dodici mesi, dodici diritti.",('12 mesi', '12 diritti')),
 ("r02",0.4,[("pagina","p02-02.png")],"Per ogni mese, una storia, i numeri giusti, i falsi miti smontati.",('Diritti in scena', 'una pagina in più, ogni mese')),
 ("r03",0.4,[("clip","settembre")],"E un QR code: lo inquadri, e parte il video.",('Inquadra il QR', 'parte il video del mese')),
 ("r04",0.4,[("clip","dicembre")],"È il regalo di Natale della CISL FP di Padova Rovigo ai suoi iscritti.",('Buone feste', 'dalla CISL FP Padova Rovigo')),
 ("r05",1.8,[("clip","novembre"),("fine",None)],"Te lo porta il tuo delegato. I diritti si conoscono, e si difendono insieme.",('Chiedilo', 'al tuo delegato CISL FP')),
]
