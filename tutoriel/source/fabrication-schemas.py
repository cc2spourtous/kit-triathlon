from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
P = Presentation(); P.slide_width = Inches(13.333); P.slide_height = Inches(7.5)
BL = P.slide_layouts[6]
NAVY = RGBColor(0x0f,0x3b,0x5c); RED = RGBColor(0xc8,0x10,0x2e); GREY = RGBColor(0x5b,0x65,0x73); WHITE = RGBColor(255,255,255)
def box(sl, x, y, w, h, title, lines, fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE, tcol=WHITE, size=15, lsize=11.5):
    s = sl.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = fill; s.line.color.rgb = fill
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: s.adjustments[0] = 0.12
    tf = s.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for m in ('margin_left','margin_right'): setattr(tf, m, Inches(0.08))
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = title; r.font.size = Pt(size); r.font.bold = True; r.font.color.rgb = tcol; r.font.name = 'DejaVu Sans'
    for l in lines:
        q = tf.add_paragraph(); q.alignment = PP_ALIGN.CENTER; r = q.add_run(); r.text = l; r.font.size = Pt(lsize); r.font.color.rgb = tcol; r.font.name = 'DejaVu Sans'
    return s
def text(sl, x, y, w, h, t, size=26, bold=True, col=NAVY, align=PP_ALIGN.LEFT):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = align; r = p.add_run(); r.text = t; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = col; r.font.name = 'DejaVu Sans'
    return tb
def link(sl, a, b, col=RGBColor(0x9e,0xb3,0xc6), w=2.25, arrow=False, edge=False):
    c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, 0, 0, 0, 0); c.begin_connect(a, a._sp_side if False else 0) if False else None
    ax = a.left + a.width // 2; ay = a.top + a.height // 2; bx = b.left + b.width // 2; by = b.top + b.height // 2
    if edge == 'h': ax = a.left + a.width; bx = b.left
    if edge == 'v': ay = a.top + a.height; by = b.top
    c.begin_x, c.begin_y, c.end_x, c.end_y = ax, ay, bx, by; c.line.color.rgb = col; c.line.width = Pt(w)
    if arrow:
        ln = c.line._get_or_add_ln(); from lxml import etree
        t = etree.SubElement(ln, '{http://schemas.openxmlformats.org/drawingml/2006/main}tailEnd'); t.set('type', 'triangle'); t.set('w', 'med'); t.set('len', 'med')
    return c
def send_back(sl, shp):
    tree = sl.shapes._spTree; tree.remove(shp._element); tree.insert(2, shp._element)

# ---------- Schéma 1 : les principales fonctionnalités
s1 = P.slides.add_slide(BL)
text(s1, 0.5, 0.25, 12.3, 0.7, 'CC2S Kit Triathlon — les principales fonctionnalités', 28)
text(s1, 0.5, 0.85, 12.3, 0.4, 'Une application pour planifier, réaliser, analyser son entraînement de triathlon', 14, False, GREY)
C = box(s1, 5.2, 3.0, 2.95, 1.55, 'CC2S', ['Kit Triathlon', 'aide à la programmation'], RED, MSO_SHAPE.OVAL, size=24, lsize=12)
F = [ (0.45, 1.55, '📅 Semaine', ['planifier ses séances d\'entraînement,', 'valider', '=> export PDF des séances', '=> création de circuits vélo'], RGBColor(0x1d,0x7f,0xb8)),
      (3.75, 1.45, '📚 Bibliothèque', ['séances types, plans', 'exercices (vidéos, schémas)'], RGBColor(0x2f,0x8f,0x46)),
      (7.05, 1.45, '📈 Statistiques', ['volume, TSS, forme (TSB)', 'polarisé, records'], RGBColor(0x6d,0x4b,0xb3)),
      (10.0, 1.55, '🚀 Coaching mental', ['libérez votre potentiel :', 'routines, phrases clés, respiration,', 'simulation aléas et course'], RGBColor(0x2a,0x9d,0x8f)),
      (0.45, 5.0, '🏟️ Club', ['classements, défis', 'agenda club, année'], RGBColor(0xd9,0x64,0x2b)),
      (3.75, 5.45, '🤝 Ajouter son Coach', ['un athlète peut permettre à un', 'coach de générer sa', 'programmation'], RGBColor(0x8a,0x5a,0x2b)),
      (7.05, 5.45, 'Strava', ['activités importées', 'fichiers FIT, GPX'], RGBColor(0xc0,0x8a,0x00)),
      (10.0, 5.0, '⚙️ Profil et zones', ['VMA, FTP, temps au 400 m', 'allures et watts calculés'], NAVY)]
for x, y, t, L, col in F:
    b = box(s1, x, y, 2.85, 1.35, t, L, col); l = link(s1, C, b); send_back(s1, l)
text(s1, 0.5, 6.95, 12.3, 0.4, 'Développé par CC2S — Coach Consultant Santé & Sport pour tous · contenus générés par IA, à adapter à votre niveau', 11, False, GREY, PP_ALIGN.CENTER)

# ---------- Schéma 2 : accéder aux fonctionnalités
s2 = P.slides.add_slide(BL)
text(s2, 0.5, 0.25, 12.3, 0.7, 'Comment accéder aux fonctionnalités', 28)
text(s2, 0.5, 0.85, 12.3, 0.4, 'Ordinateur : menu à gauche · Téléphone : barre en bas de l\'écran (Réglages pour le tutoriel et « À propos »)', 14, False, GREY)
A = box(s2, 0.45, 2.75, 2.1, 1.3, '🔑 Connexion', ['identifiant', 'mot de passe'], GREY)
H = box(s2, 3.05, 2.3, 2.6, 2.2, '🏠 Accueil', ['phrase du jour', 'astuce du jour', 'entraînement du jour', 'classement du club', 'boutons des rubriques'], RED)
l = link(s2, A, H, NAVY, 2.5, True, 'h'); send_back(s2, l)
R = [ ('📅 Semaine', '+ d\'une journée → séance', RGBColor(0x1d,0x7f,0xb8)), ('📈 Stats', 'charge, forme, records', RGBColor(0x6d,0x4b,0xb3)),
      ('📚 Bibliothèque', 'séances, plans, exercices', RGBColor(0x2f,0x8f,0x46)), ('🚀 Coaching mental', 'routines, phrases clés, respiration · simulation aléas et course', RGBColor(0x2a,0x9d,0x8f)),
      ('🏟️ Club', 'classements, agenda, défis', RGBColor(0xd9,0x64,0x2b)), ('⚙️ Paramétrage', 'profil, Strava, abonnement', NAVY)]
for i, (t, d, col) in enumerate(R):
    b = box(s2, 6.35, 1.4 + i * 0.86, 2.85, 0.78, t, [d], col, size=13, lsize=10); l = link(s2, H, b, RGBColor(0x9e,0xb3,0xc6), 1.75, True, 'h'); send_back(s2, l)
text(s2, 9.6, 1.35, 3.4, 0.4, 'Ajouter une séance', 15, True, NAVY)
steps = ['1. « + » d\'une journée', '2. Manuelle ou Bibliothèque', '3. Sport puis temps total', '4. Type de séance', '5. Réglages (allure, séries…)', '6. Titre et résumé → agenda']
prev = None
for i, t in enumerate(steps):
    b = box(s2, 9.6, 1.8 + i * 0.78, 3.3, 0.6, t, [], RGBColor(0xee,0xf3,0xf7), tcol=NAVY, size=11.5)
    if prev is not None: l = link(s2, prev, b, NAVY, 1.5, True, 'v'); send_back(s2, l)
    prev = b
box(s2, 3.05, 5.2, 2.6, 1.2, '🎓 Tutoriel · À propos', ['en bas du menu', 'questions / réponses, version'], RGBColor(0x5b,0x65,0x73), size=12, lsize=10.5)
text(s2, 0.5, 6.95, 12.3, 0.4, 'Astuce : depuis l\'Accueil, l\'entraînement du jour s\'ouvre d\'un toucher', 11, False, GREY, PP_ALIGN.CENTER)
P.save('/home/claude/schemas/schemas-tutoriel.pptx'); print('pptx ok')
