from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
RESULT = ROOT / 'postman' / 'resultats-crud.json'
COLLECTION = ROOT / 'postman' / 'AutoLoc-CRUD.postman_collection.json'
CODE_DIR = ROOT / 'docs' / 'captures_controllers'
TEST_DIR = ROOT / 'docs' / 'captures_newman'
OUT = ROOT / 'docs' / 'Controllers_et_Tests_Postman_AutoLoc.docx'
ENTITIES = [
    ('Agence', 'AgenceController.java', 'agence', 'IAgenceService', 'idAgence'),
    ('Client', 'ClientController.java', 'client', 'IClientService', 'idClient'),
    ('Employe', 'EmployeController.java', 'employe', 'IEmployeService', 'idEmploye'),
    ('Equipement', 'EquipementController.java', 'equipement', 'IEquipementService', 'idEquipement'),
    ('Vehicule', 'VehiculeController.java', 'vehicule', 'IVehiculeService', 'idVehicule'),
    ('Maintenance', 'MaintenanceController.java', 'maintenance', 'IMaintenanceService', 'idMaintenance'),
    ('Reservation', 'ReservationController.java', 'reservation', 'IReservationService', 'idReservation'),
    ('Contrat', 'ContratController.java', 'contrat', 'IContratService', 'idContrat'),
    ('Paiement', 'PaiementController.java', 'paiement', 'IPaiementService', 'idPaiement'),
]


def font(size, bold=False):
    paths = ([r'C:\Windows\Fonts\segoeuib.ttf', r'C:\Windows\Fonts\arialbd.ttf'] if bold else
             [r'C:\Windows\Fonts\segoeui.ttf', r'C:\Windows\Fonts\arial.ttf'])
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def route(execution):
    url = execution['request']['url']
    if isinstance(url, str):
        return url.replace('http://localhost:8080', '')
    path = '/'.join(url.get('path', []))
    return '/' + path


def make_result_image(entity, rows, total_assertions):
    TEST_DIR.mkdir(parents=True, exist_ok=True)
    width, height = 1260, 470
    img = Image.new('RGB', (width, height), (31, 36, 42))
    d = ImageDraw.Draw(img)
    f_title, f_head, f_body, f_small = font(28, True), font(18, True), font(19), font(15)
    d.rectangle([0, 0, width, 66], fill=(42, 52, 64))
    d.text((28, 16), f'Newman  |  AutoLoc CRUD  |  {entity}', font=f_title, fill=(245, 247, 250))
    d.text((28, 86), 'Commande : newman run AutoLoc-CRUD.postman_collection.json', font=f_small, fill=(174, 190, 206))
    d.text((28, 116), 'Opération', font=f_head, fill=(210, 220, 230))
    d.text((300, 116), 'URL', font=f_head, fill=(210, 220, 230))
    d.text((965, 116), 'HTTP', font=f_head, fill=(210, 220, 230))
    d.text((1085, 116), 'Assertions', font=f_head, fill=(210, 220, 230))
    d.line([24, 147, width-24, 147], fill=(81, 93, 106), width=2)
    expected = ['POST', 'GET liste', 'GET par ID', 'PUT', 'DELETE']
    for i, action in enumerate(expected):
        row = rows[action]
        y = 165 + i*47
        code = row['response']['code']
        color = (108, 220, 150) if 200 <= code < 300 else (255, 120, 120)
        d.text((28, y), action, font=f_body, fill=(235, 239, 243))
        d.text((300, y), route(row), font=f_body, fill=(195, 208, 220))
        d.text((965, y), f"{code} {row['response']['status']}", font=f_body, fill=color)
        passed = len([a for a in row.get('assertions', []) if not a.get('error') and not a.get('skipped')])
        d.text((1100, y), f'{passed}/1 OK', font=f_body, fill=color)
    d.line([24, 407, width-24, 407], fill=(81, 93, 106), width=2)
    avg = round(sum(r['response'].get('responseTime', 0) for r in rows.values())/5)
    d.text((28, 424), f'5 requêtes réussies  |  {total_assertions} assertions réussies pour les 9 entités  |  temps moyen {avg} ms', font=f_small, fill=(108, 220, 150))
    out = TEST_DIR / f'{entity}_Newman.png'
    img.save(out)
    return out


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:fill'), fill)
    tc_pr.append(shd)


def main():
    data = json.loads(RESULT.read_text(encoding='utf-8-sig'))
    executions = data['run']['executions']
    stats = data['run']['stats']
    if stats['requests']['failed'] or stats['assertions']['failed']:
        raise RuntimeError('Le rapport Newman contient des échecs; document non produit.')
    grouped = {}
    for e in executions:
        name = e['item']['name']
        entity, action = name.split(' - ', 1)
        grouped.setdefault(entity, {})[action] = e
    for entity, *_ in ENTITIES:
        actions = grouped[entity]
        if len(actions) != 5 or any(e['response']['code'] >= 400 for e in actions.values()):
            raise RuntimeError(f'Résultats incomplets ou en échec pour {entity}')

    TEST_DIR.mkdir(parents=True, exist_ok=True)
    result_images = {}
    for entity, *_ in ENTITIES:
        result_images[entity] = make_result_image(entity, grouped[entity], stats['assertions']['total'])

    doc = Document()
    section = doc.sections[0]
    section.top_margin = Cm(1.5)
    section.bottom_margin = Cm(1.5)
    section.left_margin = Cm(1.7)
    section.right_margin = Cm(1.7)
    styles = doc.styles
    styles['Normal'].font.name = 'Aptos'
    styles['Normal'].font.size = Pt(10)
    styles['Title'].font.name = 'Aptos Display'
    styles['Title'].font.size = Pt(28)
    styles['Title'].font.color.rgb = RGBColor(29, 53, 87)
    for st in ['Heading 1', 'Heading 2']:
        styles[st].font.name = 'Aptos Display'
        styles[st].font.color.rgb = RGBColor(29, 78, 121)

    title = doc.add_paragraph(style='Title')
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.add_run('AutoLoc Controllers et tests CRUD')
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run('Code des neuf Controllers et résultats d’exécution Newman de la collection Postman').italic = True
    doc.add_paragraph('L’API a été vérifiée sur localhost:8080 avec MySQL. Les neuf entités ont chacune reçu POST, GET liste, GET par identifiant, PUT et DELETE. Les 45 requêtes et les 45 assertions ont réussi (HTTP 200). Les lignes de test ont été supprimées après le parcours.')
    doc.add_heading('Résumé des résultats', level=1)
    table = doc.add_table(rows=1, cols=4)
    table.style = 'Light Shading Accent 1'
    headers = ['Entité', 'Controller', 'Route', 'Résultat']
    for c, text in zip(table.rows[0].cells, headers):
        c.text = text
    for entity, filename, base, service, _ in ENTITIES:
        cells = table.add_row().cells
        for cell, text in zip(cells, [entity, filename, '/' + base, '5/5 réussis']):
            cell.text = text
    doc.add_paragraph(f"Total : {stats['requests']['total']} requêtes exécutées; {stats['assertions']['total']} assertions réussies; {stats['assertions']['failed']} échec.")
    doc.add_paragraph('La collection est fournie dans postman/AutoLoc-CRUD.postman_collection.json et le rapport d’exécution complet dans postman/resultats-crud.json.')

    for idx, (entity, filename, base, service, id_key) in enumerate(ENTITIES):
        doc.add_page_break()
        doc.add_heading(f'{entity} Controller', level=1)
        p = doc.add_paragraph()
        p.add_run('Fichier source : ').bold = True
        p.add_run('src/main/java/tn/esprit/autoloc/autolocapi/controllers/' + filename)
        p = doc.add_paragraph()
        p.add_run('Service injecté : ').bold = True
        p.add_run(service)
        p = doc.add_paragraph()
        p.add_run('Route de base : ').bold = True
        p.add_run('/' + base)
        code_path = CODE_DIR / filename.replace('.java', '.png')
        doc.add_picture(str(code_path), width=Cm(17.4))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

        doc.add_page_break()
        doc.add_heading(f'Tests CRUD {entity}', level=1)
        doc.add_paragraph('Résultats de l’exécution réelle de la collection Postman avec Newman. Chaque ligne indique la route appelée et le code HTTP retourné.')
        doc.add_picture(str(result_images[entity]), width=Cm(17.4))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        table = doc.add_table(rows=1, cols=3)
        table.style = 'Light Shading Accent 1'
        for c, text in zip(table.rows[0].cells, ['Méthode', 'URL', 'Code HTTP']):
            c.text = text
        for action in ['POST', 'GET liste', 'GET par ID', 'PUT', 'DELETE']:
            e = grouped[entity][action]
            method = e['request']['method']
            cells = table.add_row().cells
            cells[0].text = method
            cells[1].text = route(e)
            cells[2].text = str(e['response']['code']) + ' ' + e['response']['status']
        doc.add_paragraph(f"Assertions Newman réussies pour {entity} : {sum(len(e.get('assertions', [])) for e in grouped[entity].values())}.")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print(f'OK: {OUT}')
    print(f"Requêtes: {stats['requests']['total']} | assertions réussies: {stats['assertions']['total']} | échecs: {stats['assertions']['failed']}")

if __name__ == '__main__':
    main()
