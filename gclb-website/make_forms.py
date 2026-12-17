"""Generate GCLB's fillable referral/order PDFs into src/static/forms/.

Run:  python3 make_forms.py   (then python3 build.py)
Wording is GCLB's own. Contact details come from build.SITE.
"""
from pathlib import Path

from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

from build import SITE

ROOT = Path(__file__).parent
OUT = ROOT / "src" / "static" / "forms"
LOGO = ROOT / "assets" / "brand" / "gclb-logo-web.png"

NAVY = HexColor("#062942")
GREEN = HexColor("#3a9a1c")
BLUE = HexColor("#0280b3")
GRAY = HexColor("#5b6670")
FILL = HexColor("#eef5fa")

W, H = letter
M = 34  # page margin


class Form:
    def __init__(self, path, title, subtitle):
        self.c = canvas.Canvas(str(path), pagesize=letter)
        self.c.setTitle(f"{title} – {SITE['name']}")
        self.c.setAuthor(SITE["name"])
        self.c.setSubject(subtitle)
        self.title, self.subtitle = title, subtitle
        self.page = 0
        self.new_page()

    # ---------- page furniture ----------
    def new_page(self):
        if self.page:
            self.footer()
            self.c.showPage()
        self.page += 1
        c = self.c
        logo_h = 52
        c.drawImage(str(LOGO), M, H - M - logo_h, width=logo_h * 900 / 653, height=logo_h, mask="auto")
        c.setFillColor(NAVY)
        c.setFont("Helvetica-Bold", 15)
        c.drawRightString(W - M, H - M - 14, self.title)
        c.setFont("Helvetica", 8.5)
        c.setFillColor(GRAY)
        c.drawRightString(W - M, H - M - 27, self.subtitle)
        c.setFillColor(NAVY)
        c.setFont("Helvetica-Bold", 9)
        c.drawRightString(W - M, H - M - 41, f"FAX {SITE['fax']}   ·   PHONE {SITE['phone']}")
        c.setFont("Helvetica", 8)
        c.drawRightString(W - M, H - M - 52, f"{SITE['street']}, {SITE['city']}   ·   {SITE['email']}")
        c.setStrokeColor(GREEN)
        c.setLineWidth(2)
        c.line(M, H - M - 60, W - M, H - M - 60)
        self.y = H - M - 72

    def footer(self):
        c = self.c
        c.setFont("Helvetica", 7)
        c.setFillColor(GRAY)
        c.drawString(M, 20, f"{SITE['name']} · {SITE['street']}, {SITE['city']} · Fax {SITE['fax']} · Phone {SITE['phone']}")
        c.drawRightString(W - M, 20, f"Page {self.page}")

    def save(self):
        self.footer()
        self.c.save()

    def need(self, h):
        if self.y - h < 30:
            self.new_page()

    # ---------- content helpers ----------
    def note(self, text, size=8, color=GRAY, bold=False, x=None, width=None):
        """Wrapped paragraph."""
        c = self.c
        font = "Helvetica-Bold" if bold else "Helvetica"
        x = M if x is None else x
        width = (W - M - x) if width is None else width
        words, line, lines = text.split(), "", []
        for w in words:
            t = (line + " " + w).strip()
            if c.stringWidth(t, font, size) > width:
                lines.append(line)
                line = w
            else:
                line = t
        lines.append(line)
        c.setFont(font, size)
        c.setFillColor(color)
        for ln in lines:
            self.y -= size + 2.5
            c.drawString(x, self.y, ln)
        self.y -= 2

    def section(self, text):
        self.need(40)
        c = self.c
        self.y -= 3
        c.setFillColor(NAVY)
        c.roundRect(M, self.y - 14, W - 2 * M, 15, 3, stroke=0, fill=1)
        c.setFillColor(white)
        c.setFont("Helvetica-Bold", 8.5)
        c.drawString(M + 6, self.y - 10, text.upper())
        self.y -= 18

    def field(self, name, label, x, w, y=None, h=14, multiline=False, size=9):
        """Label above a fillable box. Returns bottom y."""
        c = self.c
        y = self.y if y is None else y
        c.setFont("Helvetica", 6.8)
        c.setFillColor(GRAY)
        c.drawString(x, y - 7, label)
        c.acroForm.textfield(
            name=name, tooltip=label, x=x, y=y - 9 - h, width=w, height=h,
            borderWidth=0.6, borderColor=HexColor("#9fb3c2"), fillColor=FILL,
            textColor=NAVY, fontSize=0 if multiline else size,
            fieldFlags="multiline" if multiline else "",
        )
        return y - 9 - h

    def row(self, specs, h=14):
        """specs: list of (name, label, width_fraction). Fills full width."""
        self.need(h + 14)
        gap = 8
        avail = W - 2 * M - gap * (len(specs) - 1)
        x = M
        bottom = self.y
        for name, label, frac in specs:
            w = avail * frac
            bottom = self.field(name, label, x, w, h=h)
            x += w + gap
        self.y = bottom - 1

    def box(self, name, label, x, y, size=8.5, checked=False, bold=False, tooltip=None):
        """Checkbox with label to the right. Returns x after label."""
        c = self.c
        c.acroForm.checkbox(
            name=name, tooltip=tooltip or label, x=x, y=y - 1, size=size,
            borderWidth=0.6, borderColor=HexColor("#6f8798"), fillColor=white,
            buttonStyle="check", checked=checked,
        )
        font = "Helvetica-Bold" if bold else "Helvetica"
        c.setFont(font, 8)
        c.setFillColor(NAVY)
        c.drawString(x + size + 3, y + 0.5, label)
        return x + size + 3 + c.stringWidth(label, font, 8) + 10

    def options(self, prefix, label, opts, x=None, y=None, lw=None):
        """Inline label + set of checkboxes on one line."""
        c = self.c
        x = M if x is None else x
        y = self.y - 11 if y is None else y
        c.setFont("Helvetica-Bold", 8)
        c.setFillColor(NAVY)
        c.drawString(x, y + 0.5, label)
        x += lw if lw else c.stringWidth(label, "Helvetica-Bold", 8) + 8
        for o in opts:
            key = "".join(ch for ch in o if ch.isalnum())[:18]
            x = self.box(f"{prefix}_{key}", o, x, y, tooltip=f"{label} {o}")
        return x

    def sign_block(self, prefix, cert):
        self.section("Practitioner certification & signature")
        self.note(cert, size=7.4, color=NAVY)
        self.y -= 3
        self.row([(f"{prefix}_md_name", "Printed name & credentials", 0.42),
                  (f"{prefix}_md_npi", "NPI", 0.2),
                  (f"{prefix}_md_phone", "Office phone", 0.19),
                  (f"{prefix}_md_fax", "Office fax", 0.19)])
        self.row([(f"{prefix}_md_practice", "Practice / facility & address", 0.6),
                  (f"{prefix}_md_contact", "Office contact for questions", 0.4)])
        # signature line is intentionally not a text field: wet or compliant e-signature only
        self.need(40)
        c = self.c
        y = self.y - 24
        c.setStrokeColor(NAVY)
        c.setLineWidth(0.8)
        c.line(M, y, M + 330, y)
        c.setFont("Helvetica", 6.8)
        c.setFillColor(GRAY)
        c.drawString(M, y - 9, "Practitioner signature (handwritten or compliant e-signature; stamps not accepted)")
        self.field(f"{prefix}_md_date", "Date signed", M + 350, W - 2 * M - 350, y=y + 17, h=15)
        self.y = y - 16


# ---------------------------------------------------------------------------
def op_form():
    f = Form(OUT / "gclb-op-referral.pdf", "Orthotic & Prosthetic Referral / Rx",
             "Fax with the patient face sheet (demographics & insurance) and recent chart notes.")
    c = f.c

    f.section("Patient")
    f.row([("pt_name", "Patient name (last, first, MI)", 0.46), ("pt_dob", "Date of birth", 0.17),
           ("pt_phone", "Best phone", 0.21), ("pt_sex", "Sex", 0.16)])
    f.row([("pt_address", "Address, city, state, ZIP", 0.62), ("pt_height", "Height", 0.19), ("pt_weight", "Weight", 0.19)])
    f.row([("pt_ins1", "Primary insurance & member ID", 0.5), ("pt_ins2", "Secondary insurance & member ID", 0.5)])

    f.section("Clinical information")
    f.row([("dx", "Diagnosis / ICD-10 code(s)", 0.72), ("surgery_date", "Date of surgery / onset", 0.28)])
    y = f.y - 11
    x = f.options("side", "Side:", ["Right", "Left", "Bilateral"], y=y)
    f.options("prognosis", "Prognosis:", ["Poor", "Fair", "Good", "Excellent"], x=x + 14, y=y)
    f.y = y - 8
    y = f.y - 11
    f.options("lon", "Length of need:", ["6 months", "12 months", "Lifetime (99 mo)", "Other: ______"], y=y)
    f.y = y - 8

    f.section("Orthotics requested")
    col = [M, M + 186, M + 372]
    items = [
        [("afo_custom", "AFO – custom (solid / hinged / carbon)"), ("afo_reaktiv", "Fabtech Re/Aktiv™ AFO"),
         ("afo_xtern", "Xtern® external AFO"), ("dafo", "Cascade DAFO® / SMO (pediatric)"),
         ("kafo", "KAFO"), ("cbrace", "C-Brace® evaluation")],
        [("ko", "Custom knee brace (KO):"), ("ko_acl", "   ACL / PCL / MCL instability"),
         ("ko_men", "   Post-op meniscus / ligament repair"), ("ko_oa", "   Knee OA unloader (medial / lateral)"),
         ("hko", "Hip / HKAFO / RGO"), ("ue", "Upper extremity (wrist / elbow / shoulder)")],
        [("spine_lso", "Spinal – LSO / TLSO"), ("spine_scol", "Scoliosis brace (Boston Brace®)"),
         ("cervical", "Cervical / CTO"), ("foot", "Custom foot orthotics"),
         ("diabetic", "Diabetic shoes & inserts*"), ("activarmor", "ActivArmor® cast / splint")],
    ]
    top = f.y - 11
    for ci, group in enumerate(items):
        for ri, (k, lab) in enumerate(group):
            f.box(f"orth_{k}", lab, col[ci], top - ri * 13, bold=lab.endswith(":"))
    f.y = top - 6 * 13 + 2
    y = f.y - 11
    f.options("fab", "Fabrication:", ["Custom-fabricated", "Custom-fitted", "Off-the-shelf", "Evaluate & treat"], y=y)
    f.y = y - 6
    f.note("*Diabetic shoes also need the statement signed by the physician managing the patient's diabetes.", size=6.8)

    f.section("Prosthetics requested")
    top = f.y - 11
    pitems = [
        [("tt", "Transtibial (below knee)"), ("tf", "Transfemoral (above knee)"), ("pf", "Partial foot / Syme's")],
        [("ul", "Upper limb (partial hand / below / above elbow)"), ("mpk", "Microprocessor knee evaluation"),
         ("bionic", "Microprocessor / powered foot evaluation")],
        [("prep", "Preparatory / initial prosthesis"), ("socket", "Replacement socket / liners"),
         ("repair", "Repair / adjustment")],
    ]
    for ci, group in enumerate(pitems):
        for ri, (k, lab) in enumerate(group):
            f.box(f"pros_{k}", lab, col[ci], top - ri * 13)
    f.y = top - 3 * 13 + 2
    y = f.y - 11
    f.options("klevel", "Functional level:", ["K0", "K1", "K2", "K3", "K4"], y=y)
    c.setFont("Helvetica", 6.8)
    c.setFillColor(GRAY)
    c.drawString(M + 300, y + 0.5, "K1 household · K2 limited community · K3 variable cadence · K4 high activity")
    f.y = y - 8

    f.section("Device details / special instructions")
    f.row([("instructions", "Describe the device, goals, or anything our practitioner should know", 1.0)], h=30)

    f.sign_block("op",
                 "I certify that I am the practitioner named below, that I have personally evaluated this patient, and that "
                 "the items ordered above are medically necessary and supported by my records. Gulf Coast Limb and Brace may "
                 "provide the follow-up adjustments, repairs and replacement parts needed to keep the device fitting and "
                 "working. Changes to this order must be initialed and dated by the practitioner.")
    f.note("Send by fax, or by encrypted email only. Please do not send patient information through our website. "
           "Gulf Coast Limb and Brace is not available for cranial helmets or mastectomy products.", size=6.8)
    f.save()


def wound_form():
    f = Form(OUT / "gclb-wound-care-order.pdf", "Surgical Dressing / PostOp Kit Order",
             "Fax with the face sheet (demographics & insurance) and notes that document each wound.")
    c = f.c

    f.section("Patient")
    f.row([("pt_name", "Patient name (last, first, MI)", 0.46), ("pt_dob", "Date of birth", 0.17),
           ("pt_phone", "Best phone", 0.37)])
    f.row([("pt_address", "Delivery address, city, state, ZIP", 1.0)])
    f.row([("pt_ins1", "Primary insurance & member ID", 0.5), ("pt_ins2", "Secondary insurance & member ID", 0.5)])
    y = f.y - 11
    x = f.options("aware", "Patient knows about this order:", ["Yes", "No"], y=y)
    f.options("allergy", "Known allergy to collagen / bovine products:", ["No", "Yes"], x=x + 14, y=y)
    f.y = y - 8

    f.section("Order")
    f.row([("order_date", "Order date", 0.18), ("start_date", "Start date", 0.18),
           ("procedure", "Procedure & date of surgery (if surgical wound)", 0.64)])
    y = f.y - 11
    f.options("lon", "Length of need:", ["30 days", "60 days", "90 days", "Other: ______"], y=y)
    f.y = y - 8

    f.section("Wound assessment")
    # table
    cols = [("Wound", 34), ("Location (incl. L / R)", 100), ("Cause / ICD-10", 88), ("L × W × D (cm)", 92),
            ("Thickness", 70), ("Drainage", 72), ("Surgical/debrided: type, date", 0)]
    total = W - 2 * M
    cols[-1] = (cols[-1][0], total - sum(w for _, w in cols[:-1]))
    xs = [M]
    for _, w in cols:
        xs.append(xs[-1] + w)
    c.setFont("Helvetica-Bold", 6.8)
    c.setFillColor(NAVY)
    hy = f.y - 8
    for (lab, _), x in zip(cols, xs):
        c.drawString(x + 2, hy, lab)
    f.y = hy - 4
    rh = 24
    for n in (1, 2, 3):
        top = f.y
        c.setStrokeColor(HexColor("#c9d6df"))
        c.setLineWidth(0.5)
        c.line(M, top, W - M, top)
        c.setFont("Helvetica-Bold", 10)
        c.setFillColor(GREEN)
        c.drawString(M + 10, top - 15, str(n))
        pad = 3
        for i, key in ((1, "loc"), (2, "dx"), (6, "debride")):
            c.acroForm.textfield(name=f"w{n}_{key}", tooltip=f"Wound {n} {cols[i][0]}", x=xs[i] + 2, y=top - rh + pad,
                                 width=cols[i][1] - 6, height=rh - 2 * pad, borderWidth=0.6,
                                 borderColor=HexColor("#9fb3c2"), fillColor=FILL, textColor=NAVY, fontSize=0,
                                 fieldFlags="multiline")
        # size L x W x D
        sw = (cols[3][1] - 18) / 3
        for j, d in enumerate("LWD"):
            fx = xs[3] + 2 + j * (sw + 6)
            c.acroForm.textfield(name=f"w{n}_{d}", tooltip=f"Wound {n} {d} cm", x=fx, y=top - rh + pad + 3,
                                 width=sw, height=rh - 2 * pad - 6, borderWidth=0.6,
                                 borderColor=HexColor("#9fb3c2"), fillColor=FILL, textColor=NAVY, fontSize=8)
            if j < 2:
                c.setFont("Helvetica", 7)
                c.setFillColor(GRAY)
                c.drawString(fx + sw + 1, top - 14, "×")
        f.box(f"w{n}_thick_partial", "Partial", xs[4] + 2, top - 10, size=7.5, tooltip=f"Wound {n} partial thickness")
        f.box(f"w{n}_thick_full", "Full", xs[4] + 2, top - 20, size=7.5, tooltip=f"Wound {n} full thickness")
        f.box(f"w{n}_drain_none", "None", xs[5] + 2, top - 10, size=7.5, tooltip=f"Wound {n} drainage none")
        f.box(f"w{n}_drain_min", "Min", xs[5] + 36, top - 10, size=7.5, tooltip=f"Wound {n} drainage minimal")
        f.box(f"w{n}_drain_mod", "Mod", xs[5] + 2, top - 20, size=7.5, tooltip=f"Wound {n} drainage moderate")
        f.box(f"w{n}_drain_heavy", "Hvy", xs[5] + 36, top - 20, size=7.5, tooltip=f"Wound {n} drainage heavy")
        f.y = top - rh
    c.line(M, f.y, W - M, f.y)
    f.y -= 2

    f.section("Dressings ordered")
    dcols = [("Product", 190), ("For wound #", 76), ("Size", 70), ("Units per change", 66),
             ("Change frequency", 82), ("Qty / 30 days", 0)]
    dcols[-1] = (dcols[-1][0], total - sum(w for _, w in dcols[:-1]))
    dx = [M]
    for _, w in dcols:
        dx.append(dx[-1] + w)
    c.setFont("Helvetica-Bold", 6.8)
    c.setFillColor(NAVY)
    hy = f.y - 8
    for (lab, _), x in zip(dcols, dx):
        c.drawString(x + 2, hy, lab)
    f.y = hy - 4
    products = [
        ("kit", "GulfCoast PostOp Kit (bundle)"),
        ("powder", "Vitále® collagen powder"),
        ("collagen", "Vitále® collagen dressing"),
        ("silicone", "Vitále® silicone border dressing"),
        ("island", "Vitále® island dressing (secondary)"),
        ("other", "Other: "),
    ]
    rh = 18
    for k, lab in products:
        top = f.y
        c.setStrokeColor(HexColor("#c9d6df"))
        c.line(M, top, W - M, top)
        if k == "other":
            f.box("d_other", "Other:", dx[0] + 2, top - 12, tooltip="Other dressing")
            c.acroForm.textfield(name="d_other_name", tooltip="Other dressing name", x=dx[0] + 48, y=top - rh + 3,
                                 width=dcols[0][1] - 52, height=rh - 6, borderWidth=0.6,
                                 borderColor=HexColor("#9fb3c2"), fillColor=FILL, textColor=NAVY, fontSize=8)
        else:
            f.box(f"d_{k}", lab, dx[0] + 2, top - 12, bold=(k == "kit"))
        for j in (1, 2, 3):
            f.box(f"d_{k}_w{j}", str(j), dx[1] + 2 + (j - 1) * 24, top - 12, size=7.5,
                  tooltip=f"{lab} for wound {j}")
        for i, key in ((2, "size"), (3, "per"), (4, "freq"), (5, "qty")):
            c.acroForm.textfield(name=f"d_{k}_{key}", tooltip=f"{lab} {dcols[i][0]}", x=dx[i] + 2, y=top - rh + 3,
                                 width=dcols[i][1] - 6, height=rh - 6, borderWidth=0.6,
                                 borderColor=HexColor("#9fb3c2"), fillColor=FILL, textColor=NAVY, fontSize=8)
        f.y = top - rh
    c.line(M, f.y, W - M, f.y)
    f.y -= 4
    y = f.y - 11
    f.box("substitute_ok", "GCLB may substitute an equivalent dressing of the same type and size", M, y)
    f.box("brace_needed", "Post-op brace also needed (attach Rx or our O&P form)", M + 330, y)
    f.y = y - 6
    f.row([("instructions", "Wound care instructions / notes", 1.0)], h=24)

    f.sign_block("wc",
                 "I certify that I am the practitioner named below, that I have evaluated the wound(s) described, and that "
                 "the dressings ordered are medically necessary and supported by my records. Changes to this order must be "
                 "initialed and dated by the practitioner.")
    f.note("Coverage reminders: Medicare covers surgical dressings for wounds that were surgically created or debrided. "
           "Chart notes should show the wound type, location, size and drainage. Wounds should be re-evaluated at least "
           "monthly; please send updated notes for continued supplies. Send by fax, or by encrypted email only.", size=6.8)
    f.save()


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    op_form()
    wound_form()
    print("Wrote", *sorted(p.name for p in OUT.glob("*.pdf")))
