"""
Genere postman/Atelier-Keywords-Scenarios-01-18.postman_collection.json.

Parcours :
  00 - Setup    : cree 2 agences, 5 vehicules, 2 reservations, 2 maintenances (marques et noms uniques par run)
  01..18        : un GET par scenario + tests sur les donnees creees et sur la condition du scenario
  99 - Cleanup  : supprime toutes les donnees de test

Les tests verifient a la fois que les donnees de test sont presentes et que TOUS les resultats
respectent la condition, donc la collection reste valable sur une base qui contient deja des donnees.

Usage : python postman/build_keyword_collection.py
"""

import json
import uuid
from pathlib import Path

OUT = Path(__file__).with_name("Atelier-Keywords-Scenarios-01-18.postman_collection.json")


def js(*lines):
    return {"type": "text/javascript", "exec": list(lines)}


def item(name, method, url, tests=(), body=None, prerequest=()):
    req = {"method": method, "header": [], "url": "{{baseUrl}}/" + url}
    if body is not None:
        req["header"] = [{"key": "Content-Type", "value": "application/json"}]
        req["body"] = {"mode": "raw", "raw": json.dumps(body, indent=2, ensure_ascii=False),
                       "options": {"raw": {"language": "json"}}}
    events = []
    if prerequest:
        events.append({"listen": "prerequest", "script": js(*prerequest)})
    events.append({"listen": "test", "script": js(*tests)})
    return {"name": name, "event": events, "request": req}


OK = "pm.test('HTTP 200', function () { pm.response.to.have.status(200); });"
LIST = "var r = pm.response.json(); pm.test('Reponse = liste', function () { pm.expect(r).to.be.an('array'); });"


def contains(var_list):
    ids = ", ".join(f"pm.collectionVariables.get('{v}')" for v in var_list)
    return (f"pm.test('Contient les donnees de test attendues', function () {{ var ids = r.map(function (x) {{ return String(x.idVehicule || x.idAgence || x.idReservation || x.idMaintenance); }});"
            f" [{ids}].forEach(function (id) {{ pm.expect(ids).to.include(String(id)); }}); }});")


def excludes(var_list):
    ids = ", ".join(f"pm.collectionVariables.get('{v}')" for v in var_list)
    return (f"pm.test('Exclut les donnees de test hors critere', function () {{ var ids = r.map(function (x) {{ return String(x.idVehicule || x.idAgence || x.idReservation || x.idMaintenance); }});"
            f" [{ids}].forEach(function (id) {{ pm.expect(ids).to.not.include(String(id)); }}); }});")


def every(label, cond):
    return f"pm.test('{label}', function () {{ r.forEach(function (x) {{ pm.expect({cond}).to.eql(true); }}); }});"


def save_id(var, field):
    return f"pm.test('Cree', function () {{ pm.expect(pm.response.code).to.be.within(200, 299); }}); pm.collectionVariables.set('{var}', pm.response.json().{field});"


def vehicule(var, immat, marque, modele, cat, tarif, statut, agence_var):
    return item(f"00 - Setup vehicule {modele}", "POST", "vehicule", [save_id(var, "idVehicule")],
                {"immatriculation": f"{immat}-{{{{runId}}}}", "marque": marque, "modele": modele, "categorie": cat,
                 "tarifJournalier": tarif, "statut": statut, "agence": {"idAgence": f"{{{{{agence_var}}}}}"}})


M = "KwToyota{{runId}}"   # marque unique par run
setup = [
    item("00 - Setup agence Centre", "POST", "agence", [save_id("agence1", "idAgence")],
         {"nom": "Kw{{runId}} Centre", "ville": "KwVille{{runId}}", "adresse": "Test", "telephone": "00000000"},
         prerequest=["pm.collectionVariables.set('runId', Date.now().toString().slice(-9));"]),
    item("00 - Setup agence Nord", "POST", "agence", [save_id("agence2", "idAgence")],
         {"nom": "Kw{{runId}} Nord", "ville": "KwAutre{{runId}}", "adresse": "Test", "telephone": "00000000"}),
    vehicule("v1", "KW1", M, "KwCorolla{{runId}}", "BERLINE", 90, "DISPONIBLE", "agence1"),
    vehicule("v2", "KW2", M, "KwRav{{runId}}", "SUV", 140, "LOUE", "agence1"),
    vehicule("v3", "KW3", "KwKia{{runId}}", "KwPicanto{{runId}}", "CITADINE", 45, "DISPONIBLE", "agence2"),
    vehicule("v4", "KW4", "KwHyundai{{runId}}", "KwTucson{{runId}}", "SUV", 80, "DISPONIBLE", "agence2"),
    vehicule("v5", "KW5", "KwRenault{{runId}}", "KwKangoo{{runId}}", "UTILITAIRE", 60, "MAINTENANCE", "agence1"),
    item("00 - Setup reservation passee", "POST", "reservation", [save_id("res1", "idReservation")],
         {"dateDebut": "2001-03-01", "dateFin": "2001-03-05", "statut": "CONFIRMEE", "vehicule": {"idVehicule": "{{v1}}"}}),
    item("00 - Setup reservation future", "POST", "reservation", [save_id("res2", "idReservation")],
         {"dateDebut": "2099-07-10", "dateFin": "2099-07-20", "statut": "EN_ATTENTE", "vehicule": {"idVehicule": "{{v3}}"}}),
    item("00 - Setup maintenance dans la periode", "POST", "maintenance", [save_id("m1", "idMaintenance")],
         {"dateDebut": "2001-02-01", "dateFin": "2001-02-10", "description": "Kw vidange", "vehicule": {"idVehicule": "{{v5}}"}}),
    item("00 - Setup maintenance hors periode", "POST", "maintenance", [save_id("m2", "idMaintenance")],
         {"dateDebut": "2001-08-01", "dateFin": "2001-08-15", "description": "Kw freins", "vehicule": {"idVehicule": "{{v2}}"}}),
]

T = "Number(x.tarifJournalier)"
scenarios = [
    item("01 - Vehicules par marque exacte", "GET", f"vehicule/marque?marque={M}",
         [OK, LIST, contains(["v1", "v2"]), every("Marque exacte", f"x.marque === '{M}'".replace("{{runId}}", "' + pm.collectionVariables.get('runId') + '"))]),
    item("02 - Vehicules par categorie (SUV)", "GET", "vehicule/categorie?categorie=SUV",
         [OK, LIST, contains(["v2", "v4"]), excludes(["v1", "v3", "v5"]), every("Categorie SUV", "x.categorie === 'SUV'")]),
    item("03 - Vehicules DISPONIBLES", "GET", "vehicule/disponibles",
         [OK, LIST, contains(["v1", "v3", "v4"]), excludes(["v2", "v5"]), every("Statut DISPONIBLE", "x.statut === 'DISPONIBLE'")]),
    item("04 - Agences par ville", "GET", "agence/ville?ville=KwVille{{runId}}",
         [OK, LIST, contains(["agence1"]), excludes(["agence2"])]),
    item("05 - Marque contenant une chaine", "GET", "vehicule/marque-contient?chaine=Toyota{{runId}}",
         [OK, LIST, contains(["v1", "v2"]), excludes(["v3", "v4", "v5"]),
          every("Marque contient la chaine", "x.marque.indexOf('Toyota' + pm.collectionVariables.get('runId')) >= 0")]),
    item("06 - Modele commencant par une chaine", "GET", "vehicule/modele-commence?prefixe=KwCor",
         [OK, LIST, contains(["v1"]), excludes(["v2", "v3", "v4", "v5"]), every("Modele commence par KwCor", "x.modele.indexOf('KwCor') === 0")]),
    item("07 - Agences dont le nom se termine par", "GET", "agence/nom-termine?suffixe={{runId}} Centre",
         [OK, LIST, contains(["agence1"]), excludes(["agence2"])]),
    item("08 - Tarif > 100 DT", "GET", "vehicule/tarif-superieur?tarif=100",
         [OK, LIST, contains(["v2"]), excludes(["v1", "v3", "v4", "v5"]), every("Tarif > 100", f"{T} > 100")]),
    item("09 - Tarif < 50 DT", "GET", "vehicule/tarif-inferieur?tarif=50",
         [OK, LIST, contains(["v3"]), excludes(["v1", "v2", "v4", "v5"]), every("Tarif < 50", f"{T} < 50")]),
    item("10 - Tarif >= 80 DT", "GET", "vehicule/tarif-superieur-egal?tarif=80",
         [OK, LIST, contains(["v1", "v2", "v4"]), excludes(["v3", "v5"]), every("Tarif >= 80", f"{T} >= 80")]),
    item("11 - Marque donnee ET DISPONIBLE", "GET", f"vehicule/disponibles/marque?marque={M}",
         [OK, LIST, contains(["v1"]), excludes(["v2"]), every("Statut DISPONIBLE", "x.statut === 'DISPONIBLE'")]),
    item("12 - Categorie SUV OU BERLINE", "GET", "vehicule/suv-ou-berline",
         [OK, LIST, contains(["v1", "v2", "v4"]), excludes(["v3", "v5"]), every("SUV ou BERLINE", "x.categorie === 'SUV' || x.categorie === 'BERLINE'")]),
    item("13 - Marque donnee ET tarif < 100 DT", "GET", f"vehicule/marque-tarif-inferieur?marque={M}&tarif=100",
         [OK, LIST, contains(["v1"]), excludes(["v2"]), every("Tarif < 100", f"{T} < 100")]),
    item("14 - Reservations debut apres une date", "GET", "reservation/debut-apres?date=2098-12-31",
         [OK, LIST, contains(["res2"]), excludes(["res1"]), every("Debut apres 2098-12-31", "x.dateDebut > '2098-12-31'")]),
    item("15 - Reservations fin avant une date", "GET", "reservation/fin-avant?date=2002-01-01",
         [OK, LIST, contains(["res1"]), excludes(["res2"]), every("Fin avant 2002-01-01", "x.dateFin < '2002-01-01'")]),
    item("16 - Maintenances fin entre deux dates", "GET", "maintenance/fin-entre?dateMin=2001-01-01&dateMax=2001-06-30",
         [OK, LIST, contains(["m1"]), excludes(["m2"]), every("Fin dans la periode", "x.dateFin >= '2001-01-01' && x.dateFin <= '2001-06-30'")]),
    item("17 - Disponibles tries par tarif croissant", "GET", "vehicule/disponibles/tarif-croissant",
         [OK, LIST, contains(["v1", "v3", "v4"]), every("Statut DISPONIBLE", "x.statut === 'DISPONIBLE'"),
          "pm.test('Tri croissant', function () { for (var i = 1; i < r.length; i++) { pm.expect(Number(r[i].tarifJournalier)).to.be.at.least(Number(r[i-1].tarifJournalier)); } });"]),
    item("18 - Vehicules tries par tarif decroissant", "GET", "vehicule/tarif-decroissant",
         [OK, LIST, contains(["v1", "v2", "v3", "v4", "v5"]),
          "pm.test('Tri decroissant', function () { for (var i = 1; i < r.length; i++) { pm.expect(Number(r[i].tarifJournalier)).to.be.at.most(Number(r[i-1].tarifJournalier)); } });"]),
]

DEL = "pm.test('Supprime', function () { pm.expect(pm.response.code).to.be.within(200, 299); });"
cleanup = [item(f"99 - Cleanup {kind} {{{{{var}}}}}", "DELETE", f"{kind}/delete/{{{{{var}}}}}", [DEL])
           for kind, var in [("reservation", "res1"), ("reservation", "res2"), ("maintenance", "m1"), ("maintenance", "m2"),
                             ("vehicule", "v1"), ("vehicule", "v2"), ("vehicule", "v3"), ("vehicule", "v4"), ("vehicule", "v5"),
                             ("agence", "agence1"), ("agence", "agence2")]]

collection = {
    "info": {
        "_postman_id": str(uuid.uuid5(uuid.NAMESPACE_URL, "autoloc-atelier-keywords-01-18")),
        "name": "Atelier Keywords - Scenarios 01-18",
        "description": "Teste les 18 scenarios de l'atelier Keywords (methodes derivees Spring Data JPA). "
                       "Le parcours cree des donnees de test uniques, verifie chaque endpoint, puis supprime les donnees.",
        "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json",
    },
    "item": [
        {"name": "00 - Setup", "item": setup},
        {"name": "Scenarios 01-18", "item": scenarios},
        {"name": "99 - Cleanup", "item": cleanup},
    ],
    "variable": [{"key": k, "value": ""} for k in
                 ["runId", "agence1", "agence2", "v1", "v2", "v3", "v4", "v5", "res1", "res2", "m1", "m2"]],
}

OUT.write_text(json.dumps(collection, indent=2, ensure_ascii=False), encoding="utf-8")
print("Ecrit :", OUT)
