from pathlib import Path
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs' / 'Controllers_et_Tests_Swagger_AutoLoc.docx'
CODE = ROOT / 'docs' / 'captures_controllers'
SHOTS = ROOT / 'docs' / 'captures_swagger'
ENTITIES = [
    ('Agence','AgenceController.java','IAgenceService','agence','idAgence'),
    ('Client','ClientController.java','IClientService','client','idClient'),
    ('Employe','EmployeController.java','IEmployeService','employe','idEmploye'),
    ('Equipement','EquipementController.java','IEquipementService','equipement','idEquipement'),
    ('Vehicule','VehiculeController.java','IVehiculeService','vehicule','idVehicule'),
    ('Maintenance','MaintenanceController.java','IMaintenanceService','maintenance','idMaintenance'),
    ('Reservation','ReservationController.java','IReservationService','reservation','idReservation'),
    ('Contrat','ContratController.java','IContratService','contrat','idContrat'),
    ('Paiement','PaiementController.java','IPaiementService','paiement','idPaiement'),
]

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tcPr.append(shd)

def borders(table):
    tblPr = table._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        e = OxmlElement('w:'+edge); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'4'); e.set(qn('w:color'),'D9D9D9'); b.append(e)
    tblPr.append(b)

def cell_margins(cell, top=90, start=120, bottom=90, end=120):
    tc = cell._tc; tcPr = tc.get_or_add_tcPr(); m = OxmlElement('w:tcMar')
    for edge,val in [('top',top),('start',start),('bottom',bottom),('end',end)]:
        n=OxmlElement('w:'+edge); n.set(qn('w:w'),str(val)); n.set(qn('w:type'),'dxa'); m.append(n)
    tcPr.append(m)

def format_table(table, header_color='1F4E78'):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    borders(table)
    for row_idx,row in enumerate(table.rows):
        for cell in row.cells:
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            cell_margins(cell)
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(1)
                for run in p.runs:
                    run.font.name='Aptos'; run.font.size=Pt(9)
            if row_idx == 0:
                shade(cell,header_color)
                for p in cell.paragraphs:
                    for run in p.runs: run.font.bold=True; run.font.color.rgb=RGBColor(255,255,255)
            elif row_idx % 2 == 0: shade(cell,'F2F6FA')

def set_widths(table, widths):
    for row in table.rows:
        for cell,w in zip(row.cells,widths): cell.width=Cm(w)

def page_number(p):
    p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    r=p.add_run('AutoLoc  •  ')
    r.font.name='Aptos'; r.font.size=Pt(8); r.font.color.rgb=RGBColor(100,100,100)
    fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); p._p.append(fld)

def main():
    for entity,filename,service,base,id_key in ENTITIES:
        assert (CODE/(filename.replace('.java','.png'))).exists(), filename
        assert (SHOTS/(entity+'.jpg')).exists(), entity
    doc=Document()
    sec=doc.sections[0]
    sec.page_width=Cm(21.59); sec.page_height=Cm(27.94)
    sec.top_margin=Cm(1.5); sec.bottom_margin=Cm(1.5); sec.left_margin=Cm(1.6); sec.right_margin=Cm(1.6)
    styles=doc.styles
    styles['Normal'].font.name='Aptos'; styles['Normal'].font.size=Pt(10.5); styles['Normal'].font.color.rgb=RGBColor(0,0,0)
    styles['Normal'].paragraph_format.space_after=Pt(6)
    for sn in ('Title','Heading 1','Heading 2'):
        styles[sn].font.name='Aptos Display'; styles[sn].font.color.rgb=RGBColor(0,0,0)
    styles['Title'].font.size=Pt(27)
    styles['Heading 1'].font.size=Pt(19)
    styles['Heading 2'].font.size=Pt(14)
    page_number(sec.footer.paragraphs[0])

    p=doc.add_paragraph(style='Title'); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.add_run('AutoLoc Controllers et tests CRUD avec Swagger')
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=p.add_run('Code des Controllers et vérification des neuf entités'); r.italic=True; r.font.size=Pt(13)
    doc.add_paragraph('Ce dossier rassemble le code de présentation d’AutoLoc et les résultats des essais effectués dans Swagger UI sur l’API locale. Les neuf entités ont été parcourues avec les méthodes POST, GET, PUT et DELETE : création, lecture de la liste, lecture par identifiant, modification et suppression. Les opérations CRUD vérifiées ont répondu HTTP 200.')
    doc.add_paragraph('Les requêtes ont été exécutées sur http://localhost:8080/swagger-ui/index.html avec la base MySQL locale. Les captures Swagger présentées ci-dessous montrent l’opération GET de chaque entité et sa réponse HTTP 200 ; le tableau associé récapitule les cinq opérations CRUD vérifiées. Les identifiants ont été générés par l’API lors des créations. Les enregistrements temporaires liés ont été supprimés à la fin du parcours.')
    doc.add_heading('Synthèse des essais',level=1)
    t=doc.add_table(rows=1,cols=4); t.style='Table Grid'
    for c,v in zip(t.rows[0].cells,['Entité','Controller','Service utilisé','CRUD']): c.text=v
    for entity,filename,service,base,id_key in ENTITIES:
        cells=t.add_row().cells
        for c,v in zip(cells,[entity,filename,service,'5/5 · HTTP 200']): c.text=v
    set_widths(t,[3.1,5.1,4.7,3.5]); format_table(t)
    p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(8)
    p.add_run('Parcours exécuté : ').bold=True
    p.add_run('45 opérations principales (5 par entité), avec vérification supplémentaire de la liste après modification. Une première tentative de création de véhicule a référencé une agence qui n’existait plus; après lecture de la liste et remplacement par l’agence valide, le scénario véhicule a réussi.')

    for entity,filename,service,base,id_key in ENTITIES:
        doc.add_page_break()
        doc.add_heading(f'{entity} Controller',level=1)
        p=doc.add_paragraph(); p.add_run('Fichier : ').bold=True; p.add_run(f'src/main/java/tn/esprit/autoloc/autolocapi/controllers/{filename}')
        p=doc.add_paragraph(); p.add_run('Service injecté : ').bold=True; p.add_run(service)
        p=doc.add_paragraph(); p.add_run('Route de base : ').bold=True; p.add_run('/'+base)
        img=CODE/(filename.replace('.java','.png'))
        doc.add_picture(str(img),width=Cm(17.5))
        doc.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER

        doc.add_page_break()
        doc.add_heading(f'Tests CRUD {entity}',level=1)
        doc.add_paragraph('Capture de l’essai Swagger de la lecture de la liste. La réponse affichée est HTTP 200. Le tableau présente le résultat des opérations CRUD vérifiées pour cette entité.')
        img=SHOTS/(entity+'.jpg')
        doc.add_picture(str(img),width=Cm(17.7))
        doc.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
        rows=[('POST','/'+base,'200 OK'),('GET','/'+base,'200 OK'),('GET','/'+base+'/getById/{'+id_key+'}','200 OK'),('PUT','/'+base,'200 OK'),('DELETE','/'+base+'/delete/{'+id_key+'}','200 OK')]
        t=doc.add_table(rows=1,cols=3)
        for c,v in zip(t.rows[0].cells,['Méthode','Route Swagger','Résultat']): c.text=v
        for row in rows:
            cells=t.add_row().cells
            for c,v in zip(cells,row): c.text=v
        set_widths(t,[2.4,10.6,3.4]); format_table(t)
    doc.save(OUT)
    print(OUT)

if __name__=='__main__': main()

