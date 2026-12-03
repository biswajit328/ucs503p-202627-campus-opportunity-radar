"""ReportLab fallback renderer for environments without a cached TeX bundle.

The editable, authoritative typesetting source remains main.tex and its chapter/
TikZ files. This renderer turns the same chapter prose and tables into a PDF when
LaTeX cannot be compiled offline; it does not execute or modify application code.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Flowable, Frame, Image, PageBreak, PageTemplate, Paragraph,
    Spacer, Table, TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output" / "Nexora_Final_Project_Report.pdf"
W, H = A4
NAVY = colors.HexColor("#17324D")
TEAL = colors.HexColor("#167D83")
PALE = colors.HexColor("#EAF2F4")
INK = colors.HexColor("#263238")

for name, filename in [("Nexora", "times.ttf"), ("Nexora-Bold", "timesbd.ttf"),
                       ("Nexora-Italic", "timesi.ttf"), ("Nexora-BoldItalic", "timesbi.ttf")]:
    font_path = Path("C:/Windows/Fonts") / filename
    if font_path.exists():
        pdfmetrics.registerFont(TTFont(name, str(font_path)))
    else:
        name = None
BODY_FONT = "Nexora" if "Nexora" in pdfmetrics.getRegisteredFontNames() else "Times-Roman"
BOLD_FONT = "Nexora-Bold" if "Nexora-Bold" in pdfmetrics.getRegisteredFontNames() else "Times-Bold"
ITALIC_FONT = "Nexora-Italic" if "Nexora-Italic" in pdfmetrics.getRegisteredFontNames() else "Times-Italic"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle("BodyN", parent=styles["BodyText"], fontName=BODY_FONT, fontSize=9.2,
                          leading=13.2, textColor=INK, alignment=TA_JUSTIFY, spaceAfter=6))
styles.add(ParagraphStyle("ChapN", parent=styles["Heading1"], fontName=BOLD_FONT, fontSize=18,
                          leading=22, textColor=NAVY, spaceBefore=7, spaceAfter=12, keepWithNext=True))
styles.add(ParagraphStyle("SecN", parent=styles["Heading2"], fontName=BOLD_FONT, fontSize=12.2,
                          leading=15, textColor=TEAL, spaceBefore=10, spaceAfter=5, keepWithNext=True))
styles.add(ParagraphStyle("SubN", parent=styles["Heading3"], fontName=BOLD_FONT, fontSize=10.2,
                          leading=13, textColor=NAVY, spaceBefore=7, spaceAfter=3, keepWithNext=True))
styles.add(ParagraphStyle("SmallN", parent=styles["BodyText"], fontName=BODY_FONT, fontSize=7.1,
                          leading=9.1, textColor=INK, alignment=TA_LEFT))
styles.add(ParagraphStyle("CaptionN", parent=styles["BodyText"], fontName=ITALIC_FONT, fontSize=8,
                          leading=10, textColor=INK, alignment=TA_CENTER, spaceBefore=4, spaceAfter=8))
styles.add(ParagraphStyle("CenterN", parent=styles["BodyText"], fontName=BODY_FONT, fontSize=10,
                          leading=15, alignment=TA_CENTER, textColor=INK))
FIGURE_COUNT = 0
TABLE_COUNT = 0

LABEL_TEXT = {
    "fig:landing": "Figure 14.1", "fig:login": "Figure 14.2", "fig:architecture": "Figure 3.1",
    "fig:archdetail": "Figure A.1", "fig:erd": "Figure B.1", "fig:usecase": "Figure C.1",
    "fig:dataflow": "Figure D.1", "fig:recoflow": "Figure E.1", "fig:submissionflow": "Figure F.1",
    "fig:authseq": "Figure G.1", "fig:deployment": "Figure H.1", "tab:reqtrace": "Table 2.1",
    "tab:stack": "Table 3.1", "tab:datadict": "Table 4.1", "tab:weights": "Table 6.1",
    "tab:api": "Table 8.1", "tab:offlineeval": "Table 11.1", "app:architecture": "Appendix A",
    "app:erd": "Appendix B", "app:usecase": "Appendix C", "app:dataflow": "Appendix D",
    "app:recommendation": "Appendix E", "app:submission": "Appendix F", "app:auth": "Appendix G",
    "app:deployment": "Appendix H", "app:screenshots": "Appendix J",
}

def latex_text(s: str) -> str:
    s = s.strip()
    s = re.sub(r"\\(?:textbf|texttt|emph|textit|mathrm|operatorname)\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\url\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\ref\{([^{}]*)\}", lambda m: LABEL_TEXT.get(m.group(1), "the cited section"), s)
    s = re.sub(r"\\(?:%|_|&|#|\$|\{|\})", lambda m: {r"\%":"%",r"\_":"_",r"\&":"&",r"\#":"#",r"\$":"$",r"\{":"{",r"\}":"}"}.get(m.group(0),""), s)
    s = s.replace("\\textbackslash", "\\").replace("\\\\", " ")
    s = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?", "", s)
    s = s.replace("$", "")
    s = s.replace("~", " ").replace("---", "—").replace("--", "–")
    s = html.escape(s, quote=False)
    s = re.sub(r"(https?://[^\s&amp;]+)", r'<link href="\1" color="#167D83">\1</link>', s)
    return s

def draw_header(canvas, doc):
    canvas.saveState()
    page = canvas.getPageNumber()
    if page > 1:
        canvas.setStrokeColor(colors.HexColor("#C7D5DB")); canvas.setLineWidth(.45)
        canvas.line(22*mm, H-17*mm, W-22*mm, H-17*mm)
        canvas.setFont(BODY_FONT, 8); canvas.setFillColor(NAVY)
        canvas.drawString(22*mm, H-13.5*mm, "NEXORA | UCS503P")
        canvas.setFont(BODY_FONT, 8); canvas.setFillColor(TEAL)
        canvas.drawRightString(W-22*mm, 13*mm, f"{page}")
        canvas.setStrokeColor(colors.HexColor("#C7D5DB"))
        canvas.line(22*mm, 18*mm, W-22*mm, 18*mm)
    canvas.restoreState()

class NexoraDoc(BaseDocTemplate):
    def __init__(self, filename):
        super().__init__(filename, pagesize=A4, leftMargin=23*mm, rightMargin=22*mm,
                         topMargin=23*mm, bottomMargin=24*mm, title="Nexora Final Project Report",
                         author="Biswajit Mandal; Hardik Satija")
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="normal")
        self.addPageTemplates([PageTemplate(id="report", frames=frame, onPage=draw_header)])
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and getattr(flowable, "style", None):
            if flowable.style.name == "ChapN":
                self.notify("TOCEntry", (0, flowable.getPlainText(), self.page))
            elif flowable.style.name == "SecN":
                self.notify("TOCEntry", (1, flowable.getPlainText(), self.page))

class Diagram(Flowable):
    def __init__(self, kind, caption):
        global FIGURE_COUNT
        FIGURE_COUNT += 1
        super().__init__(); self.kind=kind; self.caption=caption; self.width=450; self.height=185; self.figure_no=FIGURE_COUNT
    def wrap(self, aw, ah): self.width=min(aw, 450); return self.width, self.height+26
    def draw(self):
        c=self.canv; w=self.width; h=self.height
        specs={
          "system":["Users / browser","React SPA\\nVercel","FastAPI API\\nRender","Services + ORM","PostgreSQL","Gemini API"],
          "erd":["users","student_profiles","skills / interests","opportunities","eligibility","bookmarks","applications","organizations","submissions"],
          "usecase":["Student: profile, discover, recommend, save, track","Organizer: organization + announcement","Admin: review, approve / reject"],
          "dataflow":["User","React UI","FastAPI + auth","Service / repository","PostgreSQL","Gemini (extraction)"],
          "recommendation":["Profile normalization","Fetch <= 200","Filter expired/mock","Weighted score + reasons","Eligibility filter","Sort and return"],
          "submission":["Organizer + raw text","PENDING JSONB record","Admin extraction / validation","Approve or reject","APPROVED opportunity"],
          "authentication":["Browser","FastAPI login / auth dependency","PostgreSQL user lookup","bcrypt verify + HS256 JWT"],
          "deployment":["Browser","Vercel SPA","Render / FastAPI","Managed PostgreSQL","Google Gemini","GitHub Actions checks"],
        }
        labels=specs[self.kind]; n=len(labels); cols=3 if n>4 else n; rows=(n+cols-1)//cols
        pad=10; gapx=12; gapy=18; bw=(w-2*pad-(cols-1)*gapx)/cols; bh=37
        positions=[]
        for i,label in enumerate(labels):
            row=i//cols; col=i%cols; x=pad+col*(bw+gapx); y=h-pad-bh-row*(bh+gapy)
            positions.append((x,y))
            c.setFillColor(PALE if i%2==0 else colors.HexColor("#F6F8FA")); c.setStrokeColor(TEAL)
            c.roundRect(x,y,bw,bh,5,fill=1,stroke=1)
            p=Paragraph(html.escape(label).replace("\\n","<br/>"), ParagraphStyle("d",fontName=BODY_FONT,fontSize=7.4,leading=9,alignment=TA_CENTER,textColor=INK))
            pw,ph=p.wrap(bw-8,bh-4); p.drawOn(c,x+4,y+(bh-ph)/2)
        c.setStrokeColor(NAVY); c.setLineWidth(1)
        if self.kind in ("system","dataflow","recommendation"):
            for i in range(min(len(positions)-1,4)):
                x,y=positions[i]; x2,y2=positions[i+1]
                if abs(x-x2)<2: c.line(x+bw/2,y-2,x2+bw/2,y2+bh+2)
                else: c.line(x+bw,y+bh/2,x2-2,y2+bh/2)
        elif self.kind=="submission":
            for i in range(4):
                x,y=positions[i]; x2,y2=positions[i+1]; c.line(x+bw,y+bh/2,x2-2,y2+bh/2)
        else:
            for i in range(len(positions)-1):
                x,y=positions[i]; x2,y2=positions[i+1]
                if positions[i][1]==positions[i+1][1]: c.line(x+bw,y+bh/2,x2-2,y2+bh/2)
        p=Paragraph(f"Figure {self.figure_no}. {latex_text(self.caption)}",styles["CaptionN"]); pw,ph=p.wrap(w,24); p.drawOn(c,0,0)

def table_flow(env: str, body: str, caption: str):
    global TABLE_COUNT
    body=re.sub(r"\\caption\{.*?\}(?:\\label\{.*?\})?", "", body, flags=re.S)
    body=re.sub(r"\\(?:toprule|midrule|bottomrule|endfirsthead|endhead|endfoot|endlastfoot|hline|addlinespace(?:\[[^]]*\])?)", "", body)
    chunks=re.split(r"\\\\",body)
    rows=[]
    for chunk in chunks:
        chunk=chunk.strip()
        if not chunk or chunk.startswith("\\label"): continue
        cells=[c.strip() for c in chunk.split("&")]
        if len(cells)==1 and not re.search(r"[A-Za-z0-9]",cells[0]): continue
        cells=[Paragraph(latex_text(re.sub(r"\\(?:raggedright|bfseries|arraybackslash|small|textwidth)","",x)),styles["SmallN"]) for x in cells]
        rows.append(cells)
    if not rows: return []
    col_count=max(map(len,rows)); rows=[r+[Paragraph("",styles["SmallN"])]*(col_count-len(r)) for r in rows]
    available=158*mm
    t=Table(rows,colWidths=[available/col_count]*col_count,repeatRows=1,hAlign="LEFT")
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),NAVY),("TEXTCOLOR",(0,0),(-1,0),colors.white),
        ("FONTNAME",(0,0),(-1,0),BOLD_FONT),("GRID",(0,0),(-1,-1),.35,colors.HexColor("#B8C7CE")),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#F4F7F8")]),
        ("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),4),
        ("RIGHTPADDING",(0,0),(-1,-1),4),("TOPPADDING",(0,0),(-1,-1),4),
        ("BOTTOMPADDING",(0,0),(-1,-1),4)]))
    TABLE_COUNT += 1
    return [Spacer(1,4),t,Paragraph(f"Table {TABLE_COUNT}. {latex_text(caption)}",styles["CaptionN"]),Spacer(1,5)]

def add_prose(story, text):
    text=re.sub(r"\\(?:noindent|small|centering|textwidth|displaymath)","",text)
    text=re.sub(r"\\label\{.*?\}|\\(?:needspace|FloatBarrier)\{.*?\}","",text)
    text=re.sub(r"\\(?:begin|end)\{(?:itemize|enumerate)\}(?:\[[^]]*\])?", "", text)
    text=re.sub(r"\\item\s*", "•  ", text)
    text=re.sub(r"\\begin\{equation\}(.*?)\\end\{equation\}",r"<i>\1</i>",text,flags=re.S)
    text=text.replace("\\\\", " ")
    for para in re.split(r"\n\s*\n",text):
        para=para.strip()
        if not para: continue
        clean=latex_text(para)
        if clean and re.search(r"[A-Za-z0-9]",clean): story.append(Paragraph(clean,styles["BodyN"]))

def parse_chapter(path: Path, story):
    raw=path.read_text(encoding="utf-8")
    pattern=re.compile(r"\\begin\{(longtable|tabularx|tabular)\}.*?\\end\{\1\}|\\begin\{equation\}.*?\\end\{equation\}|\\input\{([^}]+)\}|\\(?:chapter|section|subsection)\*?\{[^}]+\}",re.S)
    pos=0
    for m in pattern.finditer(raw):
        add_prose(story,raw[pos:m.start()]); token=m.group(0)
        if token.startswith("\\begin{longtable}") or token.startswith("\\begin{tabular"):
            env=m.group(1); content=re.sub(r"^\\begin\{[^}]+\}.*?(?=\\toprule|\\caption|\\hline)","",token,flags=re.S)
            content=re.sub(r"\\end\{[^}]+\}$","",content)
            capmatch=re.search(r"\\caption\{(.*?)\}",token,re.S)
            caption=capmatch.group(1) if capmatch else "Table from the implementation audit"
            story.extend(table_flow(env,content,caption))
        elif token.startswith("\\begin{equation}"):
            eq=re.sub(r"\\begin\{equation\}|\\end\{equation\}|\\label\{[^}]+\}","",token)
            story.append(Paragraph(latex_text(eq),ParagraphStyle("eq",parent=styles["BodyN"],alignment=TA_CENTER,fontName=ITALIC_FONT,fontSize=10)))
        elif token.startswith("\\input"):
            key=Path(m.group(2)).stem
            cap={"system":"Application architecture and service boundaries","erd":"Entity relationship diagram derived from the model layer","usecase":"Role-oriented implemented use cases","dataflow":"Request data flow and external AI boundary","recommendation":"Deterministic recommendation workflow","submission":"Organizer submission and administrator review workflow","authentication":"Authentication and authorization request sequence","deployment":"Configured hosting and CI boundaries"}.get(key,key)
            story.append(Diagram(key,cap))
        elif token.startswith("\\chapter"):
            title=re.search(r"\{([^{}]+)\}$",token).group(1)
            idx=int(path.name[:2]); story.append(PageBreak()); story.append(Paragraph(f"Chapter {idx}. {latex_text(title)}",styles["ChapN"]))
        elif token.startswith("\\section"):
            title=re.search(r"\{([^{}]+)\}$",token).group(1)
            story.append(Paragraph(latex_text(title),styles["SecN"]))
        elif token.startswith("\\subsection"):
            title=re.search(r"\{([^{}]+)\}$",token).group(1)
            story.append(Paragraph(latex_text(title),styles["SubN"]))
        pos=m.end()
    add_prose(story,raw[pos:])

def build():
    global FIGURE_COUNT
    OUT.parent.mkdir(parents=True,exist_ok=True)
    story=[]
    story += [Spacer(1,25*mm),Paragraph("THAPAR INSTITUTE OF ENGINEERING AND TECHNOLOGY",ParagraphStyle("inst",parent=styles["CenterN"],fontName=BOLD_FONT,fontSize=12,textColor=NAVY)),Spacer(1,25*mm)]
    story.append(Paragraph("NEXORA",ParagraphStyle("title",parent=styles["CenterN"],fontName=BOLD_FONT,fontSize=31,leading=36,textColor=TEAL)))
    story.append(Paragraph("Campus Opportunity Radar",ParagraphStyle("sub",parent=styles["CenterN"],fontName=ITALIC_FONT,fontSize=19,leading=25,textColor=NAVY)))
    story += [Spacer(1,14*mm),Paragraph("FINAL PROJECT REPORT",ParagraphStyle("rpt",parent=styles["CenterN"],fontName=BOLD_FONT,fontSize=13)),Spacer(1,15*mm)]
    story.append(Paragraph("Course: UCS503P",styles["CenterN"]))
    story.append(Paragraph("Submitted by",styles["CenterN"]))
    story.append(Paragraph("Biswajit Mandal — 1024030256<br/>Hardik Satija — 1024030756",styles["CenterN"]))
    story += [Spacer(1,12*mm),Paragraph("B.E. Third Year, Computer Science and Engineering<br/>Group 3C53<br/>Supervisor: [TO BE CONFIRMED]<br/>Submission date: [TO BE CONFIRMED]",styles["CenterN"]),PageBreak()]
    story.append(Paragraph("Declaration",styles["ChapN"]))
    add_prose(story,"We declare that this report describes the Nexora implementation developed for course UCS503P and that its technical descriptions are based on the repository version audited for this report. Any external material is cited in the references. Signatures: [TO BE COMPLETED]. Date: [TO BE CONFIRMED].")
    story.append(Spacer(1,18*mm)); story.append(Paragraph("Acknowledgement",styles["ChapN"]))
    add_prose(story,"The team acknowledges the guidance recorded in the project repository for UCS503P and the support of Thapar Institute of Engineering and Technology. The repository identifies the supervisor inconsistently in two documents; the exact name and title are left for confirmation rather than inferred here.")
    story.append(Paragraph("Abstract",styles["ChapN"]))
    abstract=("Campus opportunities are announced across disconnected channels, making it difficult for students to find relevant programs and compare deadlines, eligibility, and required skills. Nexora is a full-stack web application that consolidates opportunity discovery with profile-based ranking and organizer submission review. The implementation uses a React and TypeScript single-page interface, a FastAPI backend, SQLAlchemy persistence, and PostgreSQL. Student profiles record branch, semester, year, skills, interests, and preferences. A deterministic recommendation routine assigns a weighted score over skill overlap, eligibility, category-interest similarity, deadline horizon, and delivery mode. The backend integrates Google's Gemini API to extract typed fields from raw announcement text; Pydantic validation and human administrator review are part of the workflow. JWT bearer authentication and role dependencies protect API operations. Students can search, bookmark, and track application statuses, while organizer submissions are held for administrator review. The report documents the checked-in architecture, data model, API, algorithms, deployment configuration, available test evidence, and limitations. Repository artifacts include a small five-profile offline ranking evaluation and automated tests, but the tests were not rerun for this report and no user study or load benchmark is claimed. The public deployment was inspected without authentication; private dashboards are not represented as screenshots.")
    story.append(Paragraph(abstract,styles["BodyN"]))
    story.append(Paragraph("Keywords: opportunity discovery; deterministic ranking; FastAPI; PostgreSQL; structured extraction; role-based access control.",styles["SmallN"]))
    story.append(PageBreak()); story.append(Paragraph("Contents",styles["ChapN"])); toc=TableOfContents(); toc.levelStyles=[ParagraphStyle("TOC0",fontName=BODY_FONT,fontSize=9,leading=12,leftIndent=0,firstLineIndent=0,spaceBefore=3),ParagraphStyle("TOC1",fontName=BODY_FONT,fontSize=8,leading=10,leftIndent=14,firstLineIndent=0)]; story.append(toc)
    story.extend([PageBreak(),Paragraph("List of Figures",styles["ChapN"])])
    for entry in ["Application architecture","Database entity relationship","User use cases","Request data flow","Recommendation workflow","Submission review workflow","Authentication sequence","Deployment architecture","Public landing page","Public login page"]:
        story.append(Paragraph("•  "+entry,styles["BodyN"]))
    story.extend([PageBreak(),Paragraph("List of Tables",styles["ChapN"])])
    for entry in ["Functional requirements","Technology stack","Database data dictionary","Recommendation scoring weights","API endpoint catalogue","Offline ranking evaluation"]:
        story.append(Paragraph("•  "+entry,styles["BodyN"]))
    story.append(PageBreak()); story.append(Paragraph("List of Abbreviations",styles["ChapN"]))
    abbr=[["Abbreviation","Meaning"],["AI","Artificial Intelligence"],["API","Application Programming Interface"],["CORS","Cross-Origin Resource Sharing"],["ER","Entity–Relationship"],["JWT","JSON Web Token"],["ORM","Object–Relational Mapper"],["RBAC","Role-Based Access Control"],["REST","Representational State Transfer"],["SPA","Single-Page Application"],["TIET","Thapar Institute of Engineering and Technology"]]
    t=Table([[Paragraph(latex_text(str(x)),styles["BodyN"]) for x in row] for row in abbr],colWidths=[35*mm,110*mm],repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),NAVY),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.4,colors.grey),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,PALE]),("VALIGN",(0,0),(-1,-1),"TOP")])); story.append(t)
    chapter_names={1:"introduction",2:"requirements",3:"architecture",4:"database_design",5:"feature_implementation",6:"recommendation_algorithm",7:"ai_integration",8:"api_design",9:"deployment",10:"execution",11:"testing_results",12:"future_scope",13:"conclusion"}
    for i,name in chapter_names.items(): parse_chapter(ROOT/"chapters"/(f"{i:02d}_{name}.tex"),story)
    appendix_data=[("Appendix A — System Architecture Diagram","system","As-built application and external-service boundaries"),("Appendix B — Entity–Relationship Diagram","erd","Database tables and relationships from the ORM models"),("Appendix C — Use Case Diagram","usecase","Use cases by verified user role"),("Appendix D — Data Flow Diagram","dataflow","Request flow through the system and Gemini boundary"),("Appendix E — Recommendation Workflow","recommendation","Scoring, filtering, and ranking flow"),("Appendix F — Submission Review Workflow","submission","Organizer submission and administrator decision"),("Appendix G — Authentication Sequence","authentication","Login and bearer-token authorization flow"),("Appendix H — Deployment Diagram","deployment","Configured Vercel, Render, database, Gemini, and CI boundaries")]
    for title,kind,caption in appendix_data:
        story.extend([PageBreak(),Paragraph(latex_text(title),styles["ChapN"]),Diagram(kind,caption)])
    story.extend([PageBreak(),Paragraph("Appendix I — API Examples",styles["ChapN"]),Paragraph("Login with a registered account, then include the returned access token as a bearer credential for protected endpoints. The following data are examples only.",styles["BodyN"]),Paragraph("POST /auth/login<br/>Content-Type: application/json<br/>{ email: student@example.edu, password: &lt;password&gt; }<br/><br/>GET /recommendations?limit=20<br/>Authorization: Bearer &lt;access_token&gt;<br/><br/>POST /applications<br/>Authorization: Bearer &lt;access_token&gt;<br/>{ opportunity_id: 123 }",styles["SmallN"])])
    story.append(PageBreak()); story.append(Paragraph("References",styles["ChapN"]))
    refs=["Meta Open Source, React Documentation, https://react.dev/ (accessed 2 Dec. 2026).","Vite, Vite Documentation, https://vite.dev/ (accessed 2 Dec. 2026).","Tailwind Labs, Tailwind CSS Documentation, https://tailwindcss.com/docs (accessed 2 Dec. 2026).","S. Ramirez, FastAPI Documentation, https://fastapi.tiangolo.com/ (accessed 2 Dec. 2026).","SQLAlchemy Authors, SQLAlchemy 2.0 Documentation, https://docs.sqlalchemy.org/en/20/ (accessed 2 Dec. 2026).","Pydantic, Pydantic Documentation, https://docs.pydantic.dev/latest/ (accessed 2 Dec. 2026).","SQLAlchemy Authors, Alembic Documentation, https://alembic.sqlalchemy.org/ (accessed 2 Dec. 2026).","PostgreSQL Global Development Group, PostgreSQL Documentation, https://www.postgresql.org/docs/ (accessed 2 Dec. 2026).","Google, Gemini API Documentation, https://ai.google.dev/gemini-api/docs (accessed 2 Dec. 2026).","Neon, Neon Documentation, https://neon.tech/docs (accessed 2 Dec. 2026).","Render, Render Documentation, https://render.com/docs (accessed 2 Dec. 2026).","Vercel, Vercel Documentation, https://vercel.com/docs (accessed 2 Dec. 2026).","Nexora project repository source, migrations, frontend, deployment configuration, and test/evaluation artifacts, audited 2 Dec. 2026."]
    for i,r in enumerate(refs,1): story.append(Paragraph(f"[{i}] {latex_text(r)}",styles["BodyN"]))
    story.append(PageBreak()); story.append(Paragraph("Appendix J — Additional Public Screenshots",styles["ChapN"]))
    for name,caption in [("landing.png","Public landing page captured from the deployed frontend on 2 December 2026. Marketing cards are not treated as proof of implementation."),("login.png","Public login screen captured from the deployed frontend on 2 December 2026. No credentials were entered.")]:
        FIGURE_COUNT += 1
        im=Image(str(ROOT/"figures"/"screenshots"/name)); im._restrictSize(158*mm,90*mm); story.extend([im,Paragraph(f"Figure {FIGURE_COUNT}. {caption}",styles["CaptionN"]),Spacer(1,5)])
    doc=NexoraDoc(str(OUT)); doc.multiBuild(story)
    print(f"Wrote {OUT}")

if __name__=="__main__": build()
