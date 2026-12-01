"""
Construit docs/Atelier_Keywords_Scenarios_1_5_8_11_17.docx a partir des captures d'ecran
reelles prises dans IntelliJ (code du Repository) et Postman (tests).

Les captures brutes (plein ecran) sont dans docs/captures_keywords/raw/. Le script les recadre
sur la zone utile et encadre en rouge les lignes du scenario, sans modifier leur contenu.

Usage : python docs/build_keywords_docx.py
"""

from pathlib import Path

from PIL import Image, ImageDraw
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

DOCS = Path(__file__).resolve().parent
RAW = DOCS / "captures_keywords" / "raw"
OUT_IMG = DOCS / "captures_keywords"
OUT_DOCX = DOCS / "Atelier_Keywords_Scenarios_1_5_8_11_17.docx"

CODE_CROP = (95, 85, 1240, 985)       # editeur IntelliJ
POSTMAN_CROP = (480, 85, 1245, 990)   # requete + statut + corps de la reponse
RED = (230, 40, 40)

SCENARIOS = [
    {
        "num": 1,
        "titre": "Rechercher tous les vehicules ayant une marque precise",
        "entite": "Vehicule",
        "attributs": "marque (String)",
        "keywords": "Aucun keyword : egalite simple (findBy + nom de l'attribut)",
        "methode": "List<Vehicule> findByMarque(String marque);",
        "sql": "WHERE v.marque = ?",
        "service": "rechercherVehiculesParMarque(String marque)",
        "endpoint": "GET /vehicule/marque?marque=Toyota",
        "code": ("repo_top.png", (255, 322, 1010, 380)),
        "postman": "s01_postman.png",
        "resultat": "HTTP 200 OK : les 3 vehicules de marque Toyota (Corolla, RAV4, Yaris).",
    },
    {
        "num": 5,
        "titre": "Rechercher les vehicules dont la marque contient une chaine saisie",
        "entite": "Vehicule",
        "attributs": "marque (String)",
        "keywords": "Containing",
        "methode": "List<Vehicule> findByMarqueContaining(String chaine);",
        "sql": "WHERE v.marque LIKE %chaine%",
        "service": "rechercherVehiculesParMarqueContenant(String chaine)",
        "endpoint": "GET /vehicule/marque-contient?chaine=yo",
        "code": ("repo_top.png", (255, 596, 1010, 654)),
        "postman": "s05_postman.png",
        "resultat": "HTTP 200 OK : la chaine \"yo\" est contenue dans \"Toyota\", les 3 Toyota sont retournees.",
    },
    {
        "num": 8,
        "titre": "Rechercher les vehicules dont le tarif est superieur a 100 DT",
        "entite": "Vehicule",
        "attributs": "tarifJournalier (BigDecimal)",
        "keywords": "GreaterThan",
        "methode": "List<Vehicule> findByTarifJournalierGreaterThan(BigDecimal tarif);",
        "sql": "WHERE v.tarifJournalier > ?",
        "service": "rechercherVehiculesTarifSuperieurA(BigDecimal tarif)",
        "endpoint": "GET /vehicule/tarif-superieur?tarif=100",
        "code": ("repo_top.png", (255, 788, 1010, 848)),
        "postman": "s08_postman.png",
        "resultat": "HTTP 200 OK : RAV4 (140 DT), Tucson (120 DT) et Classe C (180 DT) ; aucun vehicule a 100 DT ou moins.",
    },
    {
        "num": 11,
        "titre": "Rechercher les vehicules d'une marque donnee ET ayant le statut DISPONIBLE",
        "entite": "Vehicule",
        "attributs": "marque (String), statut (StatutVehicule)",
        "keywords": "And",
        "methode": "List<Vehicule> findByMarqueAndStatut(String marque, StatutVehicule statut);",
        "sql": "WHERE v.marque = ? AND v.statut = ?",
        "service": "rechercherVehiculesDisponiblesParMarque(String marque) : appelle la methode avec StatutVehicule.DISPONIBLE",
        "endpoint": "GET /vehicule/disponibles/marque?marque=Toyota",
        "code": ("repo_bottom.png", (255, 340, 1100, 398)),
        "postman": "s11_postman.png",
        "resultat": "HTTP 200 OK : Toyota Corolla et Toyota Yaris (DISPONIBLE) ; le RAV4 (LOUE) est exclu.",
    },
    {
        "num": 17,
        "titre": "Afficher les vehicules disponibles classes par tarif croissant",
        "entite": "Vehicule",
        "attributs": "statut (StatutVehicule), tarifJournalier (BigDecimal)",
        "keywords": "OrderBy ... Asc",
        "methode": "List<Vehicule> findByStatutOrderByTarifJournalierAsc(StatutVehicule statut);",
        "sql": "WHERE v.statut = ? ORDER BY v.tarifJournalier ASC",
        "service": "consulterVehiculesDisponiblesParTarifCroissant() : appelle la methode avec StatutVehicule.DISPONIBLE",
        "endpoint": "GET /vehicule/disponibles/tarif-croissant",
        "code": ("repo_bottom.png", (255, 615, 1140, 673)),
        "postman": "s17_postman.png",
        "resultat": "HTTP 200 OK : 4 vehicules disponibles, du moins cher au plus cher : Picanto (45), Yaris (55), Corolla (90), Tucson (120).",
    },
]


def crop_and_mark(src, crop, box=None, out=None):
    img = Image.open(RAW / src).convert("RGB")
    if box:
        d = ImageDraw.Draw(img)
        d.rectangle(box, outline=RED, width=4)
    img = img.crop(crop)
    img.save(out)
    return out


def add_kv(doc, key, value):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(f"{key} : ")
    r.bold = True
    p.add_run(value)


def main():
    doc = Document()
    for s in doc.sections:
        s.left_margin = s.right_margin = Cm(2)
        s.top_margin = s.bottom_margin = Cm(1.8)
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(11)

    t = doc.add_heading("Atelier Keywords - Spring Data JPA", 0)
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = doc.add_paragraph("Implementation des methodes de recherche des scenarios 1, 5, 8, 11 et 17")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = doc.add_paragraph("Projet AutoLoc - Mohamed Amine Garraoui")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_heading("Demarche", 1)
    for line in [
        "Uniquement des methodes derivees Spring Data JPA : aucune requete JPQL (@Query) ni SQL native.",
        "Pour chaque scenario : methode dans le Repository, methode dans la couche Service (interface + implementation), endpoint REST dans le Controller.",
        "Types de retour : List<Vehicule>, car chaque recherche peut renvoyer zero, un ou plusieurs vehicules.",
        "Tests realises dans Postman sur l'API lancee en local (port 8081) avec une base de test contenant 6 vehicules : "
        "Toyota Corolla (BERLINE, 90 DT, DISPONIBLE), Toyota RAV4 (SUV, 140 DT, LOUE), Toyota Yaris (CITADINE, 55 DT, DISPONIBLE), "
        "Kia Picanto (CITADINE, 45 DT, DISPONIBLE), Hyundai Tucson (SUV, 120 DT, DISPONIBLE), Mercedes Classe C (BERLINE, 180 DT, MAINTENANCE).",
        "Sur les captures du code, les lignes du scenario sont encadrees en rouge.",
    ]:
        doc.add_paragraph(line, style="List Bullet")

    for s in SCENARIOS:
        doc.add_page_break()
        doc.add_heading(f"Scenario {s['num']} - {s['titre']}", 1)
        add_kv(doc, "Entite concernee", s["entite"])
        add_kv(doc, "Attribut(s) utilise(s)", s["attributs"])
        add_kv(doc, "Keyword(s)", s["keywords"])
        add_kv(doc, "Methode Repository", s["methode"])
        add_kv(doc, "Requete generee (equivalent)", s["sql"])
        add_kv(doc, "Methode Service", s["service"])
        add_kv(doc, "Endpoint REST", s["endpoint"])

        doc.add_heading("Implementation dans le Repository (VehiculeRepository)", 2)
        src, box = s["code"]
        img = crop_and_mark(src, CODE_CROP, box, OUT_IMG / f"s{s['num']:02d}_repository.png")
        doc.add_picture(str(img), width=Cm(17))
        cap = doc.add_paragraph(f"Figure : methode du scenario {s['num']} dans VehiculeRepository (IntelliJ IDEA)")
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.runs[0].italic = True

        doc.add_heading("Test dans Postman", 2)
        img = crop_and_mark(s["postman"], POSTMAN_CROP, None, OUT_IMG / f"s{s['num']:02d}_postman.png")
        doc.add_picture(str(img), width=Cm(15))
        cap = doc.add_paragraph(f"Figure : test du scenario {s['num']} dans Postman - {s['endpoint']}")
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.runs[0].italic = True
        p = doc.add_paragraph()
        r = p.add_run("Resultat obtenu : ")
        r.bold = True
        r.font.color.rgb = RGBColor(0x1F, 0x7A, 0x1F)
        p.add_run(s["resultat"])

    doc.save(OUT_DOCX)
    print("Ecrit :", OUT_DOCX)


if __name__ == "__main__":
    main()
