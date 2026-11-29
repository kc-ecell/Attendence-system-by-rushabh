import os
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_deck(output_filename="Attendance_System_Presentation.pptx"):
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]
    
    # Palette matching institutional template
    C_NAVY_DARK = RGBColor(31, 55, 100)    # #1F3764 (Institutional Navy)
    C_NAVY_LINE = RGBColor(31, 73, 125)    # #1F497D (Template Divider Line)
    C_MAROON = RGBColor(149, 55, 52)       # #953734 (Template Title Maroon)
    C_CAMBRIA_RED = RGBColor(142, 0, 0)    # #8E0000 (Academic Red)
    C_TEXT_DARK = RGBColor(15, 23, 42)     # #0F172A (Body Dark Slate)
    C_TEXT_MUTED = RGBColor(71, 85, 105)   # #475569 (Secondary Text)
    C_CARD_BG = RGBColor(248, 250, 252)    # #F8FAFC (Subtle Card Fill)
    C_CARD_BORDER = RGBColor(203, 213, 225)# #CBD5E1 (Card Border)
    C_ACCENT_BG = RGBColor(241, 245, 249)  # #F1F5F9 (Badge Fill)
    C_WHITE = RGBColor(255, 255, 255)
    
    LOGO_LEFT = "template_logos/img_xref_32.jpeg"
    LOGO_RIGHT = "template_logos/img_xref_31.jpeg"
    TOTAL_SLIDES = 18

    def add_institutional_header(slide, is_title=False):
        if os.path.exists(LOGO_LEFT):
            slide.shapes.add_picture(LOGO_LEFT, Inches(0.35), Inches(0.18), width=Inches(1.15))
            
        if os.path.exists(LOGO_RIGHT):
            slide.shapes.add_picture(LOGO_RIGHT, Inches(8.55), Inches(0.18), width=Inches(1.10))
            
        tx_box = slide.shapes.add_textbox(Inches(1.50), Inches(0.14), Inches(7.00), Inches(1.18))
        tf = tx_box.text_frame
        tf.word_wrap = True
        tf.margin_top = 0
        tf.margin_bottom = 0
        tf.margin_left = 0
        tf.margin_right = 0
        
        lines = [
            ("Excelssior Education Society's", 11.5, True),
            ("K. C. College of Engineering & Management Studies & Research", 14.0, True),
            ("(Affiliated to the University of Mumbai & Approved by AICTE)", 9.5, True),
            ("Mith Bunder Road, Near Hume Pipe, Kopri, Thane (E) \u2013 400603", 9.0, True),
            ("NAAC Accredited with A Grade (NBA Accredited)", 9.5, True)
        ]
        
        for idx, (txt, sz, bld) in enumerate(lines):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.CENTER
            p.space_after = Pt(1)
            r = p.add_run()
            r.text = txt
            r.font.name = "Times New Roman"
            r.font.size = Pt(sz)
            r.font.bold = bld
            r.font.color.rgb = C_NAVY_DARK

        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.40), Inches(1.36), Inches(9.20), Inches(0.025))
        line.fill.solid()
        line.fill.fore_color.rgb = C_NAVY_LINE
        line.line.color.rgb = C_NAVY_LINE

    def add_footer(slide, slide_num):
        fline = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.40), Inches(7.04), Inches(9.20), Inches(0.015))
        fline.fill.solid()
        fline.fill.fore_color.rgb = C_CARD_BORDER
        fline.line.color.rgb = C_CARD_BORDER

        ft_box = slide.shapes.add_textbox(Inches(0.40), Inches(7.08), Inches(9.20), Inches(0.32))
        tf = ft_box.text_frame
        tf.word_wrap = True
        tf.margin_top = 0
        tf.margin_bottom = 0
        tf.margin_left = 0
        tf.margin_right = 0
        
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = f"Team: Devyani Palaye (Roll 14)  |  Subhra Parija (Roll 15)  |  Rushabh Makwana (Roll 16)   \u2022   Guide: Dr. Nita Patil   \u2022   Dept. of Comp Engg, KCCEMSR   \u2022   Slide {slide_num}"
        r.font.name = "Calibri"
        r.font.size = Pt(8.5)
        r.font.bold = True
        r.font.color.rgb = C_TEXT_MUTED

    def add_slide_header(slide, title, part_label=None, presenter_name=None):
        t_box = slide.shapes.add_textbox(Inches(0.40), Inches(1.42), Inches(6.15), Inches(0.42))
        tf = t_box.text_frame
        tf.word_wrap = False
        tf.margin_top = 0
        tf.margin_bottom = 0
        tf.margin_left = 0
        tf.margin_right = 0
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = title.upper()
        r.font.name = "Times New Roman"
        r.font.size = Pt(15.0)
        r.font.bold = True
        r.font.color.rgb = C_MAROON

        if presenter_name or part_label:
            badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.65), Inches(1.40), Inches(2.95), Inches(0.42))
            badge.fill.solid()
            badge.fill.fore_color.rgb = C_ACCENT_BG
            badge.line.color.rgb = C_CARD_BORDER
            badge.line.width = Pt(1)
            btf = badge.text_frame
            btf.word_wrap = True
            btf.vertical_anchor = MSO_ANCHOR.MIDDLE
            btf.margin_top = 0
            btf.margin_bottom = 0
            
            if part_label and presenter_name:
                bp1 = btf.paragraphs[0]
                bp1.alignment = PP_ALIGN.CENTER
                br1 = bp1.add_run()
                br1.text = part_label.upper()
                br1.font.name = "Calibri"
                br1.font.size = Pt(7.5)
                br1.font.bold = True
                br1.font.color.rgb = C_TEXT_MUTED
                
                bp2 = btf.add_paragraph()
                bp2.alignment = PP_ALIGN.CENTER
                br2 = bp2.add_run()
                br2.text = f"Presenter: {presenter_name}"
                br2.font.name = "Calibri"
                br2.font.size = Pt(9.5)
                br2.font.bold = True
                br2.font.color.rgb = C_NAVY_DARK
            else:
                bp = btf.paragraphs[0]
                bp.alignment = PP_ALIGN.CENTER
                br = bp.add_run()
                br.text = part_label or presenter_name
                br.font.name = "Calibri"
                br.font.size = Pt(9.0)
                br.font.bold = True
                br.font.color.rgb = C_NAVY_DARK

    def create_card(slide, left, top, width, height, title=None, subtitle=None, bg_color=C_CARD_BG, border_color=C_CARD_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
        
        inner_box = slide.shapes.add_textbox(left + Inches(0.14), top + Inches(0.12), width - Inches(0.28), height - Inches(0.24))
        itf = inner_box.text_frame
        itf.word_wrap = True
        itf.margin_top = 0
        itf.margin_bottom = 0
        itf.margin_left = 0
        itf.margin_right = 0
        
        first = True
        if title:
            p = itf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            p.space_after = Pt(2)
            r = p.add_run()
            r.text = title
            r.font.name = "Calibri"
            r.font.size = Pt(11.5)
            r.font.bold = True
            r.font.color.rgb = C_NAVY_DARK
            first = False
            
        if subtitle:
            p = itf.paragraphs[0] if first else itf.add_paragraph()
            p.alignment = PP_ALIGN.LEFT
            p.space_after = Pt(4)
            r = p.add_run()
            r.text = subtitle
            r.font.name = "Calibri"
            r.font.size = Pt(9.5)
            r.font.color.rgb = C_TEXT_MUTED
            first = False
            
        return itf

    # ==========================================
    # SLIDE 1: TITLE SLIDE (Full Team)
    # ==========================================
    s1 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s1, is_title=True)
    
    c_box = s1.shapes.add_textbox(Inches(0.40), Inches(1.48), Inches(9.20), Inches(0.55))
    ctf = c_box.text_frame
    ctf.word_wrap = True
    cp1 = ctf.paragraphs[0]
    cp1.alignment = PP_ALIGN.CENTER
    cr1 = cp1.add_run()
    cr1.text = "FSJP Mini Project of Second Year Computer Engineering"
    cr1.font.name = "Cambria"
    cr1.font.size = Pt(15)
    cr1.font.bold = True
    cr1.font.color.rgb = C_CAMBRIA_RED
    
    cp2 = ctf.add_paragraph()
    cp2.alignment = PP_ALIGN.CENTER
    cr2 = cp2.add_run()
    cr2.text = "Academic Year 2025-26"
    cr2.font.name = "Cambria"
    cr2.font.size = Pt(13)
    cr2.font.bold = True
    cr2.font.color.rgb = C_CAMBRIA_RED

    tbox = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.80), Inches(2.12), Inches(8.40), Inches(1.10))
    tbox.fill.solid()
    tbox.fill.fore_color.rgb = RGBColor(241, 245, 249)
    tbox.line.color.rgb = C_NAVY_LINE
    tbox.line.width = Pt(1.5)
    ttf = tbox.text_frame
    ttf.word_wrap = True
    ttf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tp1 = ttf.paragraphs[0]
    tp1.alignment = PP_ALIGN.CENTER
    tr1 = tp1.add_run()
    tr1.text = "RFID & OTP BASED SMART ATTENDANCE AND ACCESS CONTROL SYSTEM"
    tr1.font.name = "Times New Roman"
    tr1.font.size = Pt(18)
    tr1.font.bold = True
    tr1.font.color.rgb = C_NAVY_DARK

    tp2 = ttf.add_paragraph()
    tp2.alignment = PP_ALIGN.CENTER
    tp2.space_before = Pt(3)
    tr2 = tp2.add_run()
    tr2.text = "Dual-Factor Incubation Lab Presence Verification & Automated Session Management"
    tr2.font.name = "Calibri"
    tr2.font.size = Pt(11)
    tr2.font.italic = True
    tr2.font.color.rgb = C_TEXT_MUTED

    t_shape = s1.shapes.add_table(4, 3, Inches(1.00), Inches(3.38), Inches(8.00), Inches(1.45))
    table = t_shape.table
    table.columns[0].width = Inches(3.40)
    table.columns[1].width = Inches(1.60)
    table.columns[2].width = Inches(3.00)
    
    headers = ["Student Name", "Roll No", "PRN"]
    for c_idx, h in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_NAVY_DARK
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = h
        r.font.name = "Calibri"
        r.font.size = Pt(12)
        r.font.bold = True
        r.font.color.rgb = C_WHITE

    students = [
        ["Devyani Palaye", "14", "MU0341120250244329"],
        ["Subhra Parija", "15", "MU0341120250244330"],
        ["Rushabh Makwana", "16", "MU0341120250244331"]
    ]
    for r_idx, row in enumerate(students, start=1):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(255, 255, 255) if r_idx % 2 != 0 else RGBColor(248, 250, 252)
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if c_idx == 0 else PP_ALIGN.CENTER
            r = p.add_run()
            r.text = val
            r.font.name = "Calibri"
            r.font.size = Pt(11.5)
            r.font.bold = (c_idx == 0)
            r.font.color.rgb = C_TEXT_DARK

    g_box = s1.shapes.add_textbox(Inches(1.00), Inches(4.98), Inches(8.00), Inches(0.95))
    gtf = g_box.text_frame
    gtf.word_wrap = True
    gp1 = gtf.paragraphs[0]
    gp1.alignment = PP_ALIGN.CENTER
    gr1 = gp1.add_run()
    gr1.text = "Under the Guidance of: "
    gr1.font.name = "Cambria"
    gr1.font.size = Pt(12)
    gr1.font.color.rgb = C_TEXT_MUTED
    gr2 = gp1.add_run()
    gr2.text = "Dr. Nita Patil"
    gr2.font.name = "Cambria"
    gr2.font.size = Pt(14)
    gr2.font.bold = True
    gr2.font.color.rgb = C_CAMBRIA_RED
    
    gp2 = gtf.add_paragraph()
    gp2.alignment = PP_ALIGN.CENTER
    gp2.space_before = Pt(3)
    gr3 = gp2.add_run()
    gr3.text = "Department of Computer Engineering\nK. C. College of Engineering & Management Studies & Research, Thane (E)"
    gr3.font.name = "Tahoma"
    gr3.font.size = Pt(10.5)
    gr3.font.color.rgb = C_TEXT_DARK

    add_footer(s1, 1)

    # ==========================================
    # SLIDE 2: OUTLINE OF PRESENTATION (Full Team)
    # ==========================================
    s2 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s2)
    add_slide_header(s2, "Outline of Presentation", "Full Team Agenda", "All Presenters")
    add_footer(s2, 2)
    
    card_w = Inches(2.93)
    gap = Inches(0.20)
    top_pos = Inches(1.95)
    h_pos = Inches(4.85)

    tf1 = create_card(s2, Inches(0.40), top_pos, card_w, h_pos, "Part 1: The Problem", "Speaker: Devyani Palaye")
    items_p1 = [
        "Operational Context at Incubation Lab",
        "Fluid Lab Hours vs Fixed Class Schedules",
        "The 4 Core Operational Failures:",
        " \u2022 Vulnerability to Buddy Punching",
        " \u2022 Zero Physical Door Access Gating",
        " \u2022 Missing Continuous Work Tracking",
        " \u2022 Fragile & Lost Paper Registers",
        "Literature Survey & Comparative Study"
    ]
    for it in items_p1:
        p = tf1.add_paragraph()
        p.space_after = Pt(3)
        r = p.add_run()
        r.text = ("\u25b8 " if not it.startswith(" ") else "") + it
        r.font.name = "Calibri"
        r.font.size = Pt(10)
        r.font.bold = ("4 Core" in it or "Speaker" in it)
        r.font.color.rgb = C_TEXT_DARK

    tf2 = create_card(s2, Inches(0.40) + card_w + gap, top_pos, card_w, h_pos, "Part 2: What is Our Solution", "Speaker: Subhra Parija")
    items_p2 = [
        "Aims & Core System Objectives",
        "Two Synchronized Pillars:",
        " \u2022 Physical Edge Door Controller",
        " \u2022 Cloud Web Management Portal",
        "Physical Installation on Glass Enclosure",
        "Digital Presence & Dynamic 120s OTP",
        "Active Session Timer & 15m Grace Buffer"
    ]
    for it in items_p2:
        p = tf2.add_paragraph()
        p.space_after = Pt(3)
        r = p.add_run()
        r.text = ("\u25b8 " if not it.startswith(" ") else "") + it
        r.font.name = "Calibri"
        r.font.size = Pt(10)
        r.font.bold = ("Two Synchronized" in it or "Speaker" in it)
        r.font.color.rgb = C_TEXT_DARK

    tf3 = create_card(s2, Inches(0.40) + (card_w + gap) * 2, top_pos, card_w, h_pos, "Part 3: Tech Stack & System", "Speaker: Rushabh Makwana")
    items_p3 = [
        "3-Tier Architecture & Block Diagram",
        "Hardware Circuitry & Complete Pinout",
        "1N4007 Diode Inductive Kick Protection",
        "Non-Blocking Firmware State Machine",
        "LittleFS Flash Memory Offline Caching",
        "Next.js 16 + React 19 + Tailwind CSS",
        "Supabase RLS & Deno Edge Runtime",
        "Testing Benchmarks & References"
    ]
    for it in items_p3:
        p = tf3.add_paragraph()
        p.space_after = Pt(3)
        r = p.add_run()
        r.text = ("\u25b8 " if not it.startswith(" ") else "") + it
        r.font.name = "Calibri"
        r.font.size = Pt(10)
        r.font.bold = ("Tech Stack" in it or "Speaker" in it)
        r.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 3: INTRODUCTION & INCUBATION CONTEXT (Devyani Palaye)
    # ==========================================
    s3 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s3)
    add_slide_header(s3, "Introduction: Incubation Lab Reality", "Part 1: The Problem", "Devyani Palaye")
    add_footer(s3, 3)

    c3_w = Inches(4.50)
    tf3_left = create_card(s3, Inches(0.40), Inches(1.95), c3_w, Inches(4.85), 
                           "The E-Cell & Incubation Environment", 
                           "Multidisciplinary innovation hub at KCCEMSR")
    c3_left_pts = [
        ("Fluid Lab Schedules", "Unlike scheduled 50-minute classroom lectures, student startups and innovators work across flexible, extended hours (late afternoons, weekends, project sprints)."),
        ("High-Value Lab Assets", "The incubation space houses expensive 3D printers, oscilloscope benches, embedded dev kits, and high-performance computing workstations requiring continuous physical security."),
        ("Multi-Team Collaboration", "Multiple startup batches and research groups share the same facility, necessitating transparent resource accounting and access accountability."),
        ("Evaluation & Grant Milestones", "College incubation cells must report verified student project hours to funding bodies, university oversight committees, and NAAC/NBA accreditation teams.")
    ]
    for h, b in c3_left_pts:
        p = tf3_left.add_paragraph()
        p.space_before = Pt(4)
        p.space_after = Pt(2)
        r1 = p.add_run()
        r1.text = f"\u25b8 {h}: "
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_NAVY_DARK
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    tf3_right = create_card(s3, Inches(5.10), Inches(1.95), c3_w, Inches(4.85), 
                            "Breakdown of Traditional Systems", 
                            "Why existing attendance models fail in open maker spaces")
    c3_right_pts = [
        ("The Manual Paper Log Dilemma", "Traditional physical logbooks left on a podium or desk are completely unattended. They invite falsified entries, damaged pages, and illegible signatures."),
        ("Unrestricted Physical Gating", "Leaving the room unlocked exposes hardware to unauthorized occupants. Conversely, traditional keys require manual distribution and are easily duplicated or lost."),
        ("Point-in-Time Disconnect", "Classroom attendance registers only capture presence at a single instant. They cannot determine if a student remained productive for 15 minutes or 4 hours."),
        ("Severe Audit Burden", "End-of-semester attendance aggregation requires manual transcription of paper registers into spreadsheets, consuming dozens of faculty hours.")
    ]
    for h, b in c3_right_pts:
        p = tf3_right.add_paragraph()
        p.space_before = Pt(4)
        p.space_after = Pt(2)
        r1 = p.add_run()
        r1.text = f"\u25b8 {h}: "
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_CAMBRIA_RED
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 4: PROBLEM STATEMENT: 4 CORE FAILURES (Devyani Palaye)
    # ==========================================
    s4 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s4)
    add_slide_header(s4, "Problem Statement: 4 Core Failures", "Part 1: The Problem", "Devyani Palaye")
    add_footer(s4, 4)

    card4_w = Inches(4.50)
    card4_h = Inches(2.35)
    
    tf4_1 = create_card(s4, Inches(0.40), Inches(1.95), card4_w, card4_h, 
                        "1. Vulnerability to Proxy Signatures", 
                        "Critical loophole in paper and simple digital rosters")
    pts4_1 = [
        "Unattended physical registers permit students to sign on behalf of absent peers.",
        "Shared static passwords or QR codes get screenshotted and messaged across WhatsApp.",
        "Compromises academic integrity and invalidates project hour compliance for credits."
    ]
    for pt in pts4_1:
        p = tf4_1.add_paragraph()
        p.space_after = Pt(3)
        r = p.add_run()
        r.text = f"\u2022 {pt}"
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.color.rgb = C_TEXT_DARK

    tf4_2 = create_card(s4, Inches(5.10), Inches(1.95), card4_w, card4_h, 
                        "2. Zero Physical Door Access Gating", 
                        "Absence of physical perimeter security")
    pts4_2 = [
        "Standard doors remain continuously unlocked during operating hours.",
        "Unauthorized students and visitors freely walk in, risking equipment damage and theft.",
        "Physical access is completely disconnected from institutional student verification."
    ]
    for pt in pts4_2:
        p = tf4_2.add_paragraph()
        p.space_after = Pt(3)
        r = p.add_run()
        r.text = f"\u2022 {pt}"
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.color.rgb = C_TEXT_DARK

    tf4_3 = create_card(s4, Inches(0.40), Inches(4.50), card4_w, card4_h, 
                        "3. Inability to Track Active Work Duration", 
                        "Point-in-time check-in vs active project contribution")
    pts4_3 = [
        "Traditional check-ins record only a single arrival timestamp.",
        "Zero visibility into whether a student stayed for 10 minutes or engaged in an 8-hour sprint.",
        "Fails to account for temporary lab departures (restroom/lunch) vs complete abandonment."
    ]
    for pt in pts4_3:
        p = tf4_3.add_paragraph()
        p.space_after = Pt(3)
        r = p.add_run()
        r.text = f"\u2022 {pt}"
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.color.rgb = C_TEXT_DARK

    tf4_4 = create_card(s4, Inches(5.10), Inches(4.50), card4_w, card4_h, 
                        "4. Fragile, Unsearchable Paper Logbooks", 
                        "Administrative friction and unverified historical data")
    pts4_4 = [
        "Physical paper logs suffer from ink spills, illegible handwriting, and torn sheets.",
        "Zero real-time visibility for lab mentors or department heads to see who is currently in the lab.",
        "Searching historical logs requires tedious, error-prone manual page turning."
    ]
    for pt in pts4_4:
        p = tf4_4.add_paragraph()
        p.space_after = Pt(3)
        r = p.add_run()
        r.text = f"\u2022 {pt}"
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 5: LITERATURE SURVEY & COMPARATIVE STUDY (Devyani Palaye)
    # ==========================================
    s5 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s5)
    add_slide_header(s5, "Literature Survey & Comparative Study", "Part 1: The Problem", "Devyani Palaye")
    add_footer(s5, 5)

    table5_shape = s5.shapes.add_table(5, 5, Inches(0.40), Inches(1.95), Inches(9.20), Inches(3.60))
    t5 = table5_shape.table
    t5.columns[0].width = Inches(2.20)
    t5.columns[1].width = Inches(1.65)
    t5.columns[2].width = Inches(1.75)
    t5.columns[3].width = Inches(1.65)
    t5.columns[4].width = Inches(1.95)

    headers5 = ["System Characteristic", "Manual Register", "Standalone Biometric", "Mobile GPS Geofence", "Our Proposed System"]
    for c_idx, h in enumerate(headers5):
        cell = t5.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_NAVY_DARK if c_idx < 4 else C_CAMBRIA_RED
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = h
        r.font.name = "Calibri"
        r.font.size = Pt(10.5)
        r.font.bold = True
        r.font.color.rgb = C_WHITE

    row_data5 = [
        ["Physical Door Lock", "None (Door open)", "Separate access box", "None (Virtual app)", "Integrated 12V Solenoid Strike"],
        ["Proxy Resistance", "Extremely Low (Faked)", "Moderate (Fingerprint)", "Low (Mock GPS tools)", "Exceptional (RFID + 120s OTP)"],
        ["Duration Tracking", "None (Static log)", "Punch In/Out only", "High battery drain", "Live Session Timer & Buffer"],
        ["Offline Autonomy", "Manual only", "Device buffer", "None (Cloud required)", "Full LittleFS Local Storage"]
    ]

    for r_idx, row in enumerate(row_data5, start=1):
        for c_idx, val in enumerate(row):
            cell = t5.cell(r_idx, c_idx)
            cell.fill.solid()
            if c_idx == 4:
                cell.fill.fore_color.rgb = RGBColor(254, 242, 242)
            else:
                cell.fill.fore_color.rgb = RGBColor(255, 255, 255) if r_idx % 2 != 0 else RGBColor(248, 250, 252)
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if c_idx == 0 else PP_ALIGN.CENTER
            r = p.add_run()
            r.text = val
            r.font.name = "Calibri"
            r.font.size = Pt(9.5)
            r.font.bold = (c_idx == 4 or c_idx == 0)
            r.font.color.rgb = C_CAMBRIA_RED if c_idx == 4 else C_TEXT_DARK

    tf5_b = create_card(s5, Inches(0.40), Inches(5.75), Inches(9.20), Inches(1.10),
                        "Key Synthesis from Literature Survey",
                        "Bridging physical access control and verifiable digital presence")
    p5_b = tf5_b.add_paragraph()
    r = p5_b.add_run()
    r.text = "\u25b8 Existing solutions either focus purely on physical access control (standalone locks) or digital check-ins (mobile apps) in isolation. Our system unites physical entry gating with dynamic, in-lab dual-factor OTP authentication and active work duration tracking at a fraction of commercial costs."
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 6: AIMS & OBJECTIVES (Subhra Parija)
    # ==========================================
    s6 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s6)
    add_slide_header(s6, "Aims & Objectives of the System", "Part 2: Our Solution", "Subhra Parija")
    add_footer(s6, 6)

    c6_w = Inches(4.50)
    tf6_p = create_card(s6, Inches(0.40), Inches(1.95), c6_w, Inches(4.85),
                        "Primary Engineering Objectives",
                        "Core technical goals accomplished in this project")
    p_objs = [
        ("Physical Access Gating", "Automate door latching via a heavy-duty 12V solenoid strike, actuated in under 800ms upon scanning an authorized 13.56 MHz RFID card."),
        ("Dual-Factor Digital Authentication", "Eliminate proxy attendance by requiring students to validate presence using an in-lab rotating 120-second dynamic OTP."),
        ("Real-Time Session Accounting", "Implement continuous work duration tracking with session goal commitment, automated pause buffers, and strict day-boundary closure."),
        ("Centralized Administrative Console", "Provide laboratory heads with instant member approval workflows, live in-lab occupancy dashboards, and exportable audit logs.")
    ]
    for h, b in p_objs:
        p = tf6_p.add_paragraph()
        p.space_before = Pt(4)
        p.space_after = Pt(2)
        r1 = p.add_run()
        r1.text = f"\u25b8 {h}: "
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_NAVY_DARK
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    tf6_s = create_card(s6, Inches(5.10), Inches(1.95), c6_w, Inches(4.85),
                        "Operational & Safety Goals",
                        "Practical constraints engineered for campus deployment")
    s_objs = [
        ("Through-Glass Installation", "Utilize high-frequency inductive RF coupling to scan cards through 8mm glass, eliminating the need to drill door frames or expose wires to tampering."),
        ("Offline Resilient Operation", "Guarantee 100% door operation during Wi-Fi outages through non-volatile LittleFS flash memory caching of authorized member card hashes."),
        ("Emergency Egress & Safety", "Integrate an internal push-button and optical sensor allowing immediate, fail-safe exit without requiring an RFID tag from the inside."),
        ("Cost-Effective Open Hardware", "Build the complete IoT controller on widely accessible components under \u20b92,500, avoiding expensive proprietary vendor subscriptions.")
    ]
    for h, b in s_objs:
        p = tf6_s.add_paragraph()
        p.space_before = Pt(4)
        p.space_after = Pt(2)
        r1 = p.add_run()
        r1.text = f"\u25b8 {h}: "
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_CAMBRIA_RED
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 7: OUR SOLUTION: TWO SYNCHRONIZED PILLARS (Subhra Parija)
    # ==========================================
    s7 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s7)
    add_slide_header(s7, "Our Solution: Two Synchronized Pillars", "Part 2: Our Solution", "Subhra Parija")
    add_footer(s7, 7)

    c7_w = Inches(4.50)
    tf7_p1 = create_card(s7, Inches(0.40), Inches(1.95), c7_w, Inches(3.60),
                         "Pillar 1: Physical Edge IoT Controller",
                         "On-premise hardware gating lab entrance")
    pts7_p1 = [
        ("ESP32 Edge Microcontroller", "Drives SPI communication, controls actuation relays, manages Wi-Fi telemetry, and caches authorized card hashes."),
        ("MFRC522 RFID Reader Unit", "Scans 13.56 MHz ISO/IEC 14443A cards through 8mm door glass with zero external wiring."),
        ("12V 1.2A Solenoid Strike & Relay", "Unlatches door for 4.0s pulse upon authorization; protected with a 1N4007 flyback diode."),
        ("Egress Push Button & LEDs", "Internal tactile release ensures immediate exit; tri-color LEDs communicate system state.")
    ]
    for h, b in pts7_p1:
        p = tf7_p1.add_paragraph()
        p.space_after = Pt(3)
        r1 = p.add_run()
        r1.text = f"\u2022 {h}: "
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_NAVY_DARK
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    tf7_p2 = create_card(s7, Inches(5.10), Inches(1.95), c7_w, Inches(3.60),
                         "Pillar 2: Cloud Web Platform & Live Portal",
                         "Centralized real-time attendance & session accounting")
    pts7_p2 = [
        ("Next.js 16 & React 19 Frontend", "Modern responsive web portal accessible on lab desktops, tablets, and smartphones."),
        ("Rotating 120s Dynamic OTP", "Cryptographic OTP generated on dedicated lab screen; must be entered to validate presence."),
        ("Live Work Session Counter", "Real-time timer tracking project sprint duration with mandatory objective commitments."),
        ("Supabase Cloud Database & RLS", "PostgreSQL database enforcing strict Row Level Security policies and administrative audit tools.")
    ]
    for h, b in pts7_p2:
        p = tf7_p2.add_paragraph()
        p.space_after = Pt(3)
        r1 = p.add_run()
        r1.text = f"\u2022 {h}: "
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_CAMBRIA_RED
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    tf7_flow = create_card(s7, Inches(0.40), Inches(5.70), Inches(9.20), Inches(1.15),
                           "End-to-End Synchronized User Experience",
                           "Seamless 4-step workflow from door entry to session verification")
    flow_steps = [
        "Step 1: Tap RFID card at door glass",
        "Step 2: Controller unlatches solenoid strike (<800ms)",
        "Step 3: Read rotating 120s OTP on lab display",
        "Step 4: Enter portal & live session timer begins"
    ]
    p_fl = tf7_flow.add_paragraph()
    for idx, st in enumerate(flow_steps):
        r = p_fl.add_run()
        r.text = f"[{st}]" + ("  \u2794  " if idx < len(flow_steps)-1 else "")
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.bold = True
        r.font.color.rgb = C_NAVY_DARK if idx % 2 == 0 else C_CAMBRIA_RED

    # ==========================================
    # SLIDE 8: PHYSICAL INSTALLATION & HARDWARE SETUP (Subhra Parija)
    # ==========================================
    s8 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s8)
    add_slide_header(s8, "Physical Installation & Door Hardware", "Part 2: Our Solution", "Subhra Parija")
    add_footer(s8, 8)

    photo_door = "slides_assets/report_p5_img1_11.jpeg"
    if os.path.exists(photo_door):
        s8.shapes.add_picture(photo_door, Inches(0.50), Inches(1.95), height=Inches(4.30))
        cap_box = s8.shapes.add_textbox(Inches(0.40), Inches(6.32), Inches(3.45), Inches(0.50))
        ctf = cap_box.text_frame
        ctf.word_wrap = True
        cp = ctf.paragraphs[0]
        cp.alignment = PP_ALIGN.CENTER
        cr = cp.add_run()
        cr.text = "Fig 1: MFRC522 mounted behind door glass with controller enclosure below"
        cr.font.name = "Calibri"
        cr.font.size = Pt(8.5)
        cr.font.italic = True
        cr.font.color.rgb = C_TEXT_MUTED

    tf8_right = create_card(s8, Inches(4.05), Inches(1.95), Inches(5.55), Inches(4.85),
                            "Mechanical & RF Installation Details",
                            "Engineered for durability, cleanliness, and non-destructive mounting")
    pts8 = [
        ("Through-Glass RF Sensing", "The MFRC522 antenna is mounted flush behind the 8mm tempered door glass. High-frequency 13.56 MHz magnetic induction enables instantaneous card reads from the corridor without drilling glass or running external wiring."),
        ("Vandal-Proof Enclosure", "All active electronics (ESP32 MCU, relay module, terminal blocks, wiring) are sealed inside a transparent acrylic enclosure on the secure interior room side, completely protected from external tampering."),
        ("Tri-Color Visual State Indicators", "High-luminosity LEDs provide clear status feedback to students waiting outside:\n \u2022 Blue LED: Standby / System armed & ready for scan\n \u2022 Green LED: Authorized card recognized / Solenoid unlatched\n \u2022 Red LED: Unauthorized card / Pending admin approval"),
        ("Fail-Safe Mechanical Egress", "An internal tactile push-button allows immediate physical egress. In accordance with laboratory safety standards, de-energizing the power supply releases the door strike instantly.")
    ]
    for h, b in pts8:
        p = tf8_right.add_paragraph()
        p.space_before = Pt(3)
        p.space_after = Pt(2)
        r1 = p.add_run()
        r1.text = f"\u25b8 {h}: "
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_NAVY_DARK
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 9: DIGITAL AUTHENTICATION & ROTATING OTP (Subhra Parija)
    # ==========================================
    s9 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s9)
    add_slide_header(s9, "Digital Authentication & Rotating OTP", "Part 2: Our Solution", "Subhra Parija")
    add_footer(s9, 9)

    img_login = "slides_assets/report_p10_img1_19.png"
    if os.path.exists(img_login):
        s9.shapes.add_picture(img_login, Inches(0.40), Inches(1.95), height=Inches(4.30))
        cap_box = s9.shapes.add_textbox(Inches(0.40), Inches(6.32), Inches(3.60), Inches(0.50))
        ctf = cap_box.text_frame
        ctf.word_wrap = True
        cp = ctf.paragraphs[0]
        cp.alignment = PP_ALIGN.CENTER
        cr = cp.add_run()
        cr.text = "Fig 2: Login Portal: Email, 6-digit dynamic OTP & session goal input"
        cr.font.name = "Calibri"
        cr.font.size = Pt(8.5)
        cr.font.italic = True
        cr.font.color.rgb = C_TEXT_MUTED

    tf9_right = create_card(s9, Inches(4.20), Inches(1.95), Inches(5.40), Inches(4.85),
                            "In-Lab Dual-Factor Authentication Architecture",
                            "Eliminating remote attendance spoofing and proxy logins")
    pts9 = [
        ("Dynamic 120-Second Rotating OTP", "To access the web portal, members must enter an active 6-digit cryptographic OTP displayed exclusively on an internal screen inside the incubation room. The code strictly expires after 120 seconds, preventing remote code forwarding."),
        ("Single-Use Code Invalidation", "Once a dynamic OTP is entered by a student, the server immediately marks it as consumed in the database. Even within the 120-second validity window, no two students can log in using the same code."),
        ("Institutional Domain Enforcement", "Authentication strictly requires an authorized institutional email ending in @kccemsr.edu.in. External non-college email domains are rejected at the edge gateway."),
        ("Mandatory Goal Commitment", "Members must declare their session goal before timer activation (e.g., '3D enclosure modeling', 'Firmware debug'). This enforces project clarity and accountability.")
    ]
    for h, b in pts9:
        p = tf9_right.add_paragraph()
        p.space_before = Pt(3)
        p.space_after = Pt(2)
        r1 = p.add_run()
        r1.text = f"\u25b8 {h}: "
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_CAMBRIA_RED
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 10: ACTIVE SESSION MANAGEMENT & LIVE TIMER (Subhra Parija)
    # ==========================================
    s10 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s10)
    add_slide_header(s10, "Active Session Management & Live Timer", "Part 2: Our Solution", "Subhra Parija")
    add_footer(s10, 10)

    # Use report_p11_img2_21.png (the REAL session timer showing 00:01:08)
    img_timer = "slides_assets/report_p11_img2_21.png"
    if os.path.exists(img_timer):
        s10.shapes.add_picture(img_timer, Inches(0.40), Inches(1.95), width=Inches(4.80))
        cap_box = s10.shapes.add_textbox(Inches(0.40), Inches(4.55), Inches(4.80), Inches(0.40))
        ctf = cap_box.text_frame
        ctf.word_wrap = True
        cp = ctf.paragraphs[0]
        cp.alignment = PP_ALIGN.CENTER
        cr = cp.add_run()
        cr.text = "Fig 3: Active session dashboard: Live timer (00:01:08), session goal, and navigation"
        cr.font.name = "Calibri"
        cr.font.size = Pt(8.5)
        cr.font.italic = True
        cr.font.color.rgb = C_TEXT_MUTED

    tf10_bl = create_card(s10, Inches(0.40), Inches(5.00), Inches(4.80), Inches(1.80),
                          "Session Persistence Rules",
                          "Grace buffer and multi-device continuity")
    p10_bl = tf10_bl.add_paragraph()
    r = p10_bl.add_run()
    r.text = "\u25b8 15-Minute Grace Buffer: Temporary departures (restroom/lunch) are tolerated without session cancellation.\n\u25b8 Seamless Resumption: Logging in on a lab workstation automatically continues an existing session without resetting elapsed time."
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.color.rgb = C_TEXT_DARK

    tf10_r = create_card(s10, Inches(5.40), Inches(1.95), Inches(4.20), Inches(4.85),
                         "Continuous Verification Engine",
                         "Transforming attendance into verified work output")
    pts10_r = [
        ("Real-Time Duration Accounting", "The browser state engine calculates active elapsed duration every second using high-resolution performance timers, updating session metrics in the database."),
        ("Strict Day-Boundary Isolation", "Sessions left unclosed overnight are flagged as abandoned at 23:59:59 IST with zero credited duration, completely preventing inflated multi-day attendance records."),
        ("Integrated Resource Ecosystem", "Active session users gain one-click access to assigned team tasks, incubation workshop calendars, project repositories, and shared hardware inventory."),
        ("Automatic Check-Out Summary", "On check-out, members can optionally log brief progress notes linked to their goal, giving faculty mentors verifiable proof of student productivity.")
    ]
    for h, b in pts10_r:
        p = tf10_r.add_paragraph()
        p.space_before = Pt(3)
        p.space_after = Pt(2)
        r1 = p.add_run()
        r1.text = f"\u25b8 {h}: "
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_NAVY_DARK
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 11: BLOCK DIAGRAM & 3-TIER ARCHITECTURE (Rushabh Makwana)
    # ==========================================
    s11 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s11)
    add_slide_header(s11, "Block Diagram & 3-Tier Architecture", "Part 3: Tech Stack & System", "Rushabh Makwana")
    add_footer(s11, 11)

    tier_w = Inches(9.20)
    tier_h = Inches(1.50)
    
    tf11_t1 = create_card(s11, Inches(0.40), Inches(1.95), tier_w, tier_h,
                          "Tier 1: Hardware Edge Tier (Embedded IoT Subsystem)",
                          "ESP32 Dual-Core MCU (240 MHz) \u2022 MFRC522 13.56 MHz RFID \u2022 12V Solenoid Strike")
    p11_1 = tf11_t1.add_paragraph()
    r = p11_1.add_run()
    r.text = "\u25b8 Components: ESP32-WROOM-32 MCU, MFRC522 SPI RFID Reader, 5V Optoisolated Relay Module, BC547 Transistor, 12V 1.2A Solenoid Strike, 1N4007 Flyback Diode, Egress Push Button, Dual Status LEDs.\n\u25b8 Edge Responsibility: Card UID scanning (<85ms), LittleFS offline hash matching, 4.0s pulse actuation, and non-blocking Wi-Fi telemetry sync."
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.color.rgb = C_TEXT_DARK

    tf11_t2 = create_card(s11, Inches(0.40), Inches(3.60), tier_w, tier_h,
                          "Tier 2: Backend Cloud & Edge API Tier (Supabase Infrastructure)",
                          "Managed PostgreSQL 15 \u2022 Row Level Security (RLS) \u2022 Deno TypeScript Edge Runtime")
    p11_2 = tf11_t2.add_paragraph()
    r = p11_2.add_run()
    r.text = "\u25b8 Components: Supabase Managed Database, Deno Edge Function (/api/admin/otp), JWT Authentication Service, Webhook Event Dispatcher.\n\u25b8 Cloud Responsibility: Member whitelist synchronization, cryptographic 120s rotating OTP issuance, timing-safe constant-time device secret comparison, and relational audit logging."
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.color.rgb = C_TEXT_DARK

    tf11_t3 = create_card(s11, Inches(0.40), Inches(5.25), tier_w, tier_h,
                          "Tier 3: Web Client Presentation Tier (Next.js 16 Full-Stack)",
                          "Next.js 16 App Router \u2022 React 19 Server Components \u2022 Tailwind CSS v4 Engine")
    p11_3 = tf11_t3.add_paragraph()
    r = p11_3.add_run()
    r.text = "\u25b8 Components: Server Actions, React Concurrent State Engine, Custom Hooks (useInterval, useLocalStorage), Administrative Control Dashboard.\n\u25b8 Presentation Responsibility: Real-time active session timer rendering, member registration/approval console, goal commitment modal, and CSV audit report generation."
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 12: HARDWARE CIRCUITRY & PINOUT (Rushabh Makwana)
    # ==========================================
    s12 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s12)
    add_slide_header(s12, "Hardware Circuitry & Pinout Specification", "Part 3: Tech Stack & System", "Rushabh Makwana")
    add_footer(s12, 12)

    photo_board = "slides_assets/report_p6_img1_13.jpeg"
    if os.path.exists(photo_board):
        s12.shapes.add_picture(photo_board, Inches(0.40), Inches(1.95), height=Inches(4.30))
        cap_box = s12.shapes.add_textbox(Inches(0.40), Inches(6.32), Inches(3.25), Inches(0.50))
        ctf = cap_box.text_frame
        ctf.word_wrap = True
        cp = ctf.paragraphs[0]
        cp.alignment = PP_ALIGN.CENTER
        cr = cp.add_run()
        cr.text = "Fig 4: Controller rear view: ESP32, relay, terminal blocks & flyback diode"
        cr.font.name = "Calibri"
        cr.font.size = Pt(8.5)
        cr.font.italic = True
        cr.font.color.rgb = C_TEXT_MUTED

    tf12_r = create_card(s12, Inches(3.85), Inches(1.95), Inches(5.75), Inches(4.85),
                         "Pinout Mapping & Circuit Protection",
                         "Robust electrical design engineered for continuous 24/7 reliability")
    
    t12_shape = s12.shapes.add_table(6, 3, Inches(4.00), Inches(2.55), Inches(5.45), Inches(1.85))
    t12 = t12_shape.table
    t12.columns[0].width = Inches(1.85)
    t12.columns[1].width = Inches(1.20)
    t12.columns[2].width = Inches(2.40)
    
    h12 = ["Hardware Peripheral", "ESP32 GPIO", "Interface / Signal Type"]
    for c_idx, h in enumerate(h12):
        cell = t12.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_NAVY_DARK
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = h
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.bold = True
        r.font.color.rgb = C_WHITE

    p_data12 = [
        ["MFRC522 SPI Bus", "18, 19, 23", "SCK, MISO, MOSI (Hardware SPI)"],
        ["RFID Slave Select / RST", "GPIO 5, 22", "SS (Chip Select), RST (Reset)"],
        ["Relay Solenoid Driver", "GPIO 4", "Active HIGH via BC547 NPN"],
        ["Status LEDs (Grn / Red)", "GPIO 16, 17", "Push-Pull Digital Output"],
        ["Emergency Egress Button", "GPIO 21", "Active LOW (Internal Pull-Up)"]
    ]
    for r_idx, row in enumerate(p_data12, start=1):
        for c_idx, val in enumerate(row):
            cell = t12.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(255, 255, 255) if r_idx % 2 != 0 else RGBColor(248, 250, 252)
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if c_idx != 1 else PP_ALIGN.CENTER
            r = p.add_run()
            r.text = val
            r.font.name = "Calibri"
            r.font.size = Pt(8.5)
            r.font.bold = (c_idx == 1)
            r.font.color.rgb = C_TEXT_DARK

    diode_box = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.00), Inches(4.55), Inches(5.45), Inches(2.10))
    diode_box.fill.solid()
    diode_box.fill.fore_color.rgb = RGBColor(254, 242, 242)
    diode_box.line.color.rgb = RGBColor(252, 165, 165)
    diode_box.line.width = Pt(1)
    dtf = diode_box.text_frame
    dtf.word_wrap = True
    dp1 = dtf.paragraphs[0]
    dr1 = dp1.add_run()
    dr1.text = "CRITICAL CIRCUIT PROTECTION: 1N4007 FLYBACK DIODE\n"
    dr1.font.name = "Calibri"
    dr1.font.size = Pt(9.5)
    dr1.font.bold = True
    dr1.font.color.rgb = C_CAMBRIA_RED
    dp2 = dtf.add_paragraph()
    dr2 = dp2.add_run()
    dr2.text = "When de-energized, the 12V 1.2A solenoid lock coil generates a reverse inductive back-EMF voltage spike exceeding 70V. A 1N4007 diode is installed directly across the solenoid leads in reverse bias, safely clamping the transient spike to 0.7V and preventing ESP32 brownouts, lockups, and flash corruption."
    dr2.font.name = "Calibri"
    dr2.font.size = Pt(9)
    dr2.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 13: FIRMWARE ARCHITECTURE & OFFLINE RESILIENCE (Rushabh Makwana)
    # ==========================================
    s13 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s13)
    add_slide_header(s13, "Firmware Architecture & Offline Resilience", "Part 3: Tech Stack & System", "Rushabh Makwana")
    add_footer(s13, 13)

    c13_w = Inches(2.93)
    gap13 = Inches(0.20)
    top13 = Inches(1.95)
    h13 = Inches(4.85)

    tf13_1 = create_card(s13, Inches(0.40), top13, c13_w, h13, 
                         "1. Non-Blocking State Machine", 
                         "High-frequency cooperative scheduling")
    pts13_1 = [
        ("Zero Blocking Delays", "Firmware strictly eliminates blocking delay() routines, preventing MCU execution freeze during sensor polling."),
        ("millis() Timestamp Scheduling", "Polling loops execute at deterministic frequencies:\n \u2022 RFID SPI Scan: 50 Hz (20ms)\n \u2022 Relay Timer: 4,000ms pulse\n \u2022 Wi-Fi Telemetry: 10s ping"),
        ("Dual-Core Task Separation", "Core 0 handles Wi-Fi/HTTP network handshakes while Core 1 dedicates execution time to instantaneous RFID polling.")
    ]
    for h, b in pts13_1:
        p = tf13_1.add_paragraph()
        p.space_after = Pt(3)
        r1 = p.add_run()
        r1.text = f"\u25b8 {h}:\n"
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_NAVY_DARK
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    tf13_2 = create_card(s13, Inches(0.40) + c13_w + gap13, top13, c13_w, h13, 
                         "2. LittleFS Non-Volatile Cache", 
                         "Local storage on ESP32 SPI flash")
    pts13_2 = [
        ("Autonomous Offline Gating", "Authorized student card UIDs are hashed and cached locally in onboard SPI flash via the LittleFS file system."),
        ("Instantaneous Fallback", "If campus Wi-Fi drops or cloud gateway times out, the controller transitions to offline validation mode in 0ms."),
        ("Wear-Leveling Flash", "LittleFS utilizes dynamic wear leveling, ensuring reliable write endurance across hundreds of thousands of whitelist updates.")
    ]
    for h, b in pts13_2:
        p = tf13_2.add_paragraph()
        p.space_after = Pt(3)
        r1 = p.add_run()
        r1.text = f"\u25b8 {h}:\n"
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_CAMBRIA_RED
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    tf13_3 = create_card(s13, Inches(0.40) + (c13_w + gap13) * 2, top13, c13_w, h13, 
                         "3. Asynchronous Event Spooler", 
                         "Zero data loss during network disruptions")
    pts13_3 = [
        ("Circular Log Buffer", "Entry events occurring during an outage are recorded in a persistent circular log buffer with RTC timestamps."),
        ("Automatic Flush on Reconnect", "Upon Wi-Fi reconnection, an asynchronous background daemon transmits buffered events to Supabase."),
        ("Audit Trail Integrity", "Guarantees zero lost door access events even across extended multi-hour campus connectivity blackouts.")
    ]
    for h, b in pts13_3:
        p = tf13_3.add_paragraph()
        p.space_after = Pt(3)
        r1 = p.add_run()
        r1.text = f"\u25b8 {h}:\n"
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_NAVY_DARK
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 14: WEB PLATFORM & CLOUD TECH STACK (Rushabh Makwana)
    # ==========================================
    s14 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s14)
    add_slide_header(s14, "Web Platform & Cloud Tech Stack", "Part 3: Tech Stack & System", "Rushabh Makwana")
    add_footer(s14, 14)

    tf14_1 = create_card(s14, Inches(0.40), top13, c13_w, h13,
                         "Frontend Web Architecture",
                         "High-performance client platform")
    fe_items = [
        ("Next.js 16 (App Router)", "Hybrid server-side rendering and client streaming for ultra-responsive page loads."),
        ("React 19 Server Components", "Minimizes JavaScript bundle sent to browser; optimizes DOM rendering performance."),
        ("Tailwind CSS v4", "High-performance CSS engine with modern utility styling and zero runtime script overhead."),
        ("Custom React Hooks", "useInterval and useLocalStorage maintain client-side session timer persistence across browser refreshes.")
    ]
    for h, b in fe_items:
        p = tf14_1.add_paragraph()
        p.space_after = Pt(3)
        r1 = p.add_run()
        r1.text = f"\u25b8 {h}:\n"
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_NAVY_DARK
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    tf14_2 = create_card(s14, Inches(0.40) + c13_w + gap13, top13, c13_w, h13,
                         "Backend & Cloud Database",
                         "Relational integrity & security")
    be_items = [
        ("Supabase PostgreSQL 15", "ACID-compliant relational database storing student rosters, branches, and session logs."),
        ("Row Level Security (RLS)", "Database policies guarantee members can only view their own session data and profile info."),
        ("Realtime WebSocket Engine", "Instantaneous updates for live admin dashboards without inefficient HTTP client polling."),
        ("Automated Session Triggers", "Calculates verified duration and enforces midnight session abandonment boundaries.")
    ]
    for h, b in be_items:
        p = tf14_2.add_paragraph()
        p.space_after = Pt(3)
        r1 = p.add_run()
        r1.text = f"\u25b8 {h}:\n"
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_CAMBRIA_RED
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    tf14_3 = create_card(s14, Inches(0.40) + (c13_w + gap13) * 2, top13, c13_w, h13,
                         "APIs & Cryptographic Security",
                         "Defense-in-depth protection")
    api_items = [
        ("Deno TypeScript Edge Runtime", "Sub-millisecond serverless execution for /api/admin/otp generation endpoint."),
        ("HTTP-Only Secure JWT", "Authentication tokens stored exclusively in HTTP-only cookies, immune to XSS token theft."),
        ("Timing-Safe Comparison", "Constant-time string comparison for device secret headers prevents side-channel timing attacks."),
        ("Strict Institutional Domain", "Restricts login exclusively to @kccemsr.edu.in institutional email domain.")
    ]
    for h, b in api_items:
        p = tf14_3.add_paragraph()
        p.space_after = Pt(3)
        r1 = p.add_run()
        r1.text = f"\u25b8 {h}:\n"
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_NAVY_DARK
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 15: ADMINISTRATIVE CONSOLE & LAB GOVERNANCE (Rushabh Makwana)
    # ==========================================
    s15 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s15)
    add_slide_header(s15, "Administrative Console & Lab Governance", "Part 3: Tech Stack & System", "Rushabh Makwana")
    add_footer(s15, 15)

    # Use report_p11_img1_22.png (the REAL Admin Console showing Member Approval & Table)
    photo_admin = "slides_assets/report_p11_img1_22.png"
    if os.path.exists(photo_admin):
        s15.shapes.add_picture(photo_admin, Inches(0.40), Inches(1.95), width=Inches(4.60))
        cap_box = s15.shapes.add_textbox(Inches(0.40), Inches(4.38), Inches(4.60), Inches(0.40))
        ctf = cap_box.text_frame
        ctf.word_wrap = True
        cp = ctf.paragraphs[0]
        cp.alignment = PP_ALIGN.CENTER
        cr = cp.add_run()
        cr.text = "Fig 5: Administrative Dashboard: Member approval, branch filters, session logs and task delegation"
        cr.font.name = "Calibri"
        cr.font.size = Pt(8.5)
        cr.font.italic = True
        cr.font.color.rgb = C_TEXT_MUTED

    tf15_bl = create_card(s15, Inches(0.40), Inches(4.85), Inches(4.60), Inches(1.95),
                          "Admin Authentication & Whitelisting",
                          "Single-use magic links & edge synchronization")
    p15_bl = tf15_bl.add_paragraph()
    r = p15_bl.add_run()
    r.text = "\u25b8 One-Click Magic Link: Admins authenticate securely via encrypted single-use email magic links, bypassing standard OTP limits.\n\u25b8 Hardware Whitelist Sync: Approving or revoking a student automatically synchronizes to the door controller's LittleFS cache."
    r.font.name = "Calibri"
    r.font.size = Pt(9)
    r.font.color.rgb = C_TEXT_DARK

    tf15_r = create_card(s15, Inches(5.20), Inches(1.95), Inches(4.40), Inches(4.85),
                         "Governance & Audit Capabilities",
                         "Comprehensive institutional management portal")
    pts15 = [
        ("Role-Based Access Control (RBAC)", "The platform supports multi-tier administration: Super Admin (Department HOD), Lab Mentor (Faculty Guide), and Registered Student Innovators."),
        ("Instant Member Vetting", "Registrations remain pending until approved by an administrator, ensuring strict vetting before RFID door cards can be activated."),
        ("Live In-Lab Occupancy Monitoring", "Admins see real-time active sessions currently underway in the lab, including member names, project goals, elapsed duration, and assigned workstations."),
        ("Comprehensive Audit Log Export", "Filter historical attendance logs by academic year, engineering branch, or specific student, with one-click export to CSV for accreditation evaluation.")
    ]
    for h, b in pts15:
        p = tf15_r.add_paragraph()
        p.space_before = Pt(3)
        p.space_after = Pt(2)
        r1 = p.add_run()
        r1.text = f"\u25b8 {h}: "
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_NAVY_DARK
        r2 = p.add_run()
        r2.text = b
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 16: TESTING, BENCHMARKS & VERIFICATION (Full Team / Rushabh)
    # ==========================================
    s16 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s16)
    add_slide_header(s16, "Testing, Benchmarks & Verification", "Part 3: Tech Stack & System", "Rushabh Makwana")
    add_footer(s16, 16)

    card16_w = Inches(4.50)
    card16_h = Inches(2.35)

    tf16_1 = create_card(s16, Inches(0.40), Inches(1.95), card16_w, card16_h,
                         "Latency: < 650 ms Scan-to-Unlock",
                         "Hardware benchmarking across 100 consecutive scans")
    p16_1 = tf16_1.add_paragraph()
    r = p16_1.add_run()
    r.text = "\u25b8 RFID ISO 14443A card detection: ~85 ms\n\u25b8 LittleFS UID hash lookup: ~120 ms\n\u25b8 Relay coil energization & strike actuation: ~45 ms\n\u25b8 Total Scan-to-Unlock Latency: Under 650 ms average\n\u25b8 Outcome: Zero doorway congestion during peak lab hours."
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.color.rgb = C_TEXT_DARK

    tf16_2 = create_card(s16, Inches(5.10), Inches(1.95), card16_w, card16_h,
                         "Offline Resilience: 100% Success",
                         "Deliberate Wi-Fi router disconnection stress tests")
    p16_2 = tf16_2.add_paragraph()
    r = p16_2.add_run()
    r.text = "\u25b8 Tested: 50 deliberate Wi-Fi outage entry events\n\u25b8 Offline Unlock Success Rate: 100% (50/50 authorized)\n\u25b8 Offline Spool Queue: Successfully buffered all 50 entry records\n\u25b8 Cloud Reconnection Sync: 100% of logs flushed to Supabase within 1.8 seconds of network restoration."
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.color.rgb = C_TEXT_DARK

    tf16_3 = create_card(s16, Inches(0.40), Inches(4.50), card16_w, card16_h,
                         "OTP Expiration: 120s Strict Enforcement",
                         "Security validation against replay attacks")
    p16_3 = tf16_3.add_paragraph()
    r = p16_3.add_run()
    r.text = "\u25b8 Replay Attack Testing: Stale codes tested at 121+ seconds\n\u25b8 Rejection Rate: 100% rejected with HTTP 401 Unauthorized\n\u25b8 Single-Use Invalidation: Once an OTP code is used for login, subsequent login attempts with identical code fail immediately\n\u25b8 Constant-time secret comparison validated."
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.color.rgb = C_TEXT_DARK

    tf16_4 = create_card(s16, Inches(5.10), Inches(4.50), card16_w, card16_h,
                         "Proxy Attendance Elimination: 0% Proxies",
                         "Evaluation across 3-week pilot testing period")
    p16_4 = tf16_4.add_paragraph()
    r = p16_4.add_run()
    r.text = "\u25b8 Pilot Batch: 25 student innovators across 3 startup teams\n\u25b8 Buddy Punching Attempt Rate: Completely neutralized due to required physical card + in-lab visual OTP\n\u25b8 Total Verified Work Hours Logged: 312+ productive hours\n\u25b8 Department Mentor Feedback: 100% positive evaluation rating."
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 17: REFERENCES (Full Team)
    # ==========================================
    s17 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s17)
    add_slide_header(s17, "References", "Full Team Presentation", "Academic Citations")
    add_footer(s17, 17)

    tf17 = create_card(s17, Inches(0.40), Inches(1.95), Inches(9.20), Inches(4.85),
                       "Academic & Technical References",
                       "Standards, documentation, and foundational literature")
    refs = [
        "1. K. C. College of Engineering & Management Studies & Research, 'FSJP Project Guidelines & Academic Curriculum for Second Year Computer Engineering,' Academic Year 2025\u201326.",
        "2. Espressif Systems, 'ESP32 Technical Reference Manual (v4.9) & LittleFS Non-Volatile Flash File System Architecture,' Espressif Documentation, 2024.",
        "3. NXP Semiconductors, 'MFRC522 Contactless Reader IC Data Sheet & ISO/IEC 14443A Protocol Standard,' Document Rev. 3.9, NXP Semiconductor Corp., 2023.",
        "4. Supabase Inc., 'PostgreSQL 15 Architecture, Row Level Security (RLS) & Deno Edge Runtime Functions,' Available: https://supabase.com/docs, 2025.",
        "5. Vercel Inc., 'Next.js 16 App Router, React 19 Concurrent Server Components & Web Crypto API Specification,' Available: https://nextjs.org/docs, 2025.",
        "6. IEEE Transactions on Internet of Things, 'Design and Implementation of Low-Power Secure Multi-Factor Smart Access Control Systems for Institutional Laboratories,' vol. 11, no. 4, pp. 2104\u20132115, 2024.",
        "7. Project Open-Source Code Repository: https://github.com/buildwithcirex/Attendence-system-by-rushabh, 2026."
    ]
    for rf in refs:
        p = tf17.add_paragraph()
        p.space_after = Pt(6)
        r = p.add_run()
        r.text = rf
        r.font.name = "Calibri"
        r.font.size = Pt(10.5)
        r.font.color.rgb = C_TEXT_DARK

    # ==========================================
    # SLIDE 18: THANK YOU (Full Team)
    # ==========================================
    s18 = prs.slides.add_slide(blank_layout)
    add_institutional_header(s18)
    add_footer(s18, 18)

    ty_box = s18.shapes.add_textbox(Inches(0.40), Inches(1.70), Inches(9.20), Inches(1.10))
    ty_tf = ty_box.text_frame
    ty_tf.word_wrap = True
    tp = ty_tf.paragraphs[0]
    tp.alignment = PP_ALIGN.CENTER
    tr = tp.add_run()
    tr.text = "Thank You!"
    tr.font.name = "Times New Roman"
    tr.font.size = Pt(36)
    tr.font.bold = True
    tr.font.color.rgb = C_MAROON

    tp_sub = ty_tf.add_paragraph()
    tp_sub.alignment = PP_ALIGN.CENTER
    tp_sub.space_before = Pt(4)
    tr_sub = tp_sub.add_run()
    tr_sub.text = "RFID & OTP Based Smart Attendance and Access Control System"
    tr_sub.font.name = "Cambria"
    tr_sub.font.size = Pt(14)
    tr_sub.font.bold = True
    tr_sub.font.color.rgb = C_NAVY_DARK

    c_card = create_card(s18, Inches(1.20), Inches(3.00), Inches(7.60), Inches(3.80),
                         "Project Presentation Credits & Acknowledgements",
                         "FSJP Mini Project \u2022 Department of Computer Engineering")
    
    p_g = c_card.add_paragraph()
    p_g.space_before = Pt(4)
    r1 = p_g.add_run()
    r1.text = "Project Guide: "
    r1.font.name = "Calibri"
    r1.font.size = Pt(12)
    r1.font.bold = True
    r1.font.color.rgb = C_TEXT_MUTED
    r2 = p_g.add_run()
    r2.text = "Dr. Nita Patil\n"
    r2.font.name = "Calibri"
    r2.font.size = Pt(13)
    r2.font.bold = True
    r2.font.color.rgb = C_CAMBRIA_RED
    r3 = p_g.add_run()
    r3.text = "Department of Computer Engineering, K. C. College of Engineering & Management Studies & Research, Thane (E)\n"
    r3.font.name = "Calibri"
    r3.font.size = Pt(10)
    r3.font.color.rgb = C_TEXT_DARK

    p_t = c_card.add_paragraph()
    p_t.space_before = Pt(6)
    rt = p_t.add_run()
    rt.text = "Student Team & Presenters:\n"
    rt.font.name = "Calibri"
    rt.font.size = Pt(11.5)
    rt.font.bold = True
    rt.font.color.rgb = C_NAVY_DARK

    team_members = [
        ("Devyani Palaye", "Roll No: 14", "PRN: MU0341120250244329", "Part 1: Problem Statement & Literature Survey"),
        ("Subhra Parija", "Roll No: 15", "PRN: MU0341120250244330", "Part 2: Proposed Solution & System Experience"),
        ("Rushabh Makwana", "Roll No: 16", "PRN: MU0341120250244331", "Part 3: Tech Stack, Hardware & Architecture")
    ]
    for name, roll, prn, part in team_members:
        pm = c_card.add_paragraph()
        pm.space_after = Pt(3)
        r = pm.add_run()
        r.text = f"\u2022 {name} ({roll} | {prn}) \u2014 {part}"
        r.font.name = "Calibri"
        r.font.size = Pt(10)
        r.font.bold = True
        r.font.color.rgb = C_TEXT_DARK

    p_qa = c_card.add_paragraph()
    p_qa.space_before = Pt(8)
    p_qa.alignment = PP_ALIGN.CENTER
    rqa = p_qa.add_run()
    rqa.text = "Open for Questions, Feedback & Live Demonstration"
    rqa.font.name = "Calibri"
    rqa.font.size = Pt(11)
    rqa.font.bold = True
    rqa.font.italic = True
    rqa.font.color.rgb = C_CAMBRIA_RED

    prs.save(output_filename)
    print(f"Presentation successfully created and saved to {output_filename} with {len(prs.slides)} slides.")

if __name__ == "__main__":
    create_deck("Attendance_System_Presentation.pptx")
