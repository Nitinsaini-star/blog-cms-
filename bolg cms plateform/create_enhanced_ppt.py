"""
Nexus CMS Enhanced Presentation Generator
Professional design with architecture diagrams and graphics
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_THEME_COLOR

# Create presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Enhanced Color Palette
DARK_BG = RGBColor(15, 23, 42)
CARD_BG = RGBColor(30, 41, 59)
ACCENT = RGBColor(99, 102, 241)
ACCENT_LIGHT = RGBColor(129, 140, 248)
WHITE = RGBColor(255, 255, 255)
GRAY = RGBColor(148, 163, 184)
GREEN = RGBColor(34, 197, 94)
ORANGE = RGBColor(251, 146, 60)
PINK = RGBColor(236, 72, 153)
BLUE = RGBColor(59, 130, 246)

def add_title_slide(prs, title, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background gradient effect using shapes
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK_BG
    bg.line.fill.background()
    
    # Decorative circles
    for i, (x, y, size, color) in enumerate([
        (Inches(10), Inches(-1), Inches(4), ACCENT),
        (Inches(-1), Inches(5), Inches(3), ACCENT_LIGHT),
        (Inches(11), Inches(4), Inches(2), PINK),
    ]):
        circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, size, size)
        circle.fill.solid()
        circle.fill.fore_color.rgb = color
        circle.fill.transparency = 0.8
        circle.line.fill.background()
    
    # Main title box with accent background
    title_bg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2), Inches(2.2), Inches(9.333), Inches(1.5))
    title_bg.fill.solid()
    title_bg.fill.fore_color.rgb = CARD_BG
    title_bg.line.color.rgb = ACCENT
    title_bg.line.width = Pt(2)
    title_bg.adjustments[0] = 0.1
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.4), Inches(12.333), Inches(1.2))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(60)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    # Subtitle with icon-like styling
    sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(12.333), Inches(1))
    tf = sub_box.text_frame
    p = tf.paragraphs[0]
    p.text = f"◆  {subtitle}  ◆"
    p.font.size = Pt(24)
    p.font.color.rgb = ACCENT_LIGHT
    p.alignment = PP_ALIGN.CENTER
    
    # Bottom decorative bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4), Inches(6.5), Inches(5.333), Inches(0.15))
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT
    bar.line.fill.background()
    
    return slide

def add_content_slide(prs, title, bullets, icon="★"):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK_BG
    bg.line.fill.background()
    
    # Header bar with icon
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2))
    header.fill.solid()
    header.fill.fore_color.rgb = CARD_BG
    header.line.fill.background()
    
    # Accent line under header
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(1.2), prs.slide_width, Inches(0.08))
    line.fill.solid()
    line.fill.fore_color.rgb = ACCENT
    line.line.fill.background()
    
    # Icon circle
    icon_circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.5), Inches(0.25), Inches(0.7), Inches(0.7))
    icon_circle.fill.solid()
    icon_circle.fill.fore_color.rgb = ACCENT
    icon_circle.line.fill.background()
    
    # Icon text
    icon_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(0.7), Inches(0.6))
    tf = icon_box.text_frame
    p = tf.paragraphs[0]
    p.text = icon
    p.font.size = Pt(28)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(1.4), Inches(0.3), Inches(11), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # Content cards background
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(1.6), Inches(12.333), Inches(5.4))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.fill.transparency = 0.3
    card.line.color.rgb = ACCENT
    card.line.width = Pt(1)
    card.adjustments[0] = 0.05
    
    # Content with styled bullets
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.9), Inches(11.7), Inches(4.9))
    tf = content_box.text_frame
    tf.word_wrap = True
    
    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"▸  {bullet}"
        p.font.size = Pt(22)
        p.font.color.rgb = GRAY
        p.space_after = Pt(14)
    
    return slide

def add_architecture_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK_BG
    bg.line.fill.background()
    
    # Header
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1))
    header.fill.solid()
    header.fill.fore_color.rgb = CARD_BG
    header.line.fill.background()
    
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(1), prs.slide_width, Inches(0.08))
    line.fill.solid()
    line.fill.fore_color.rgb = ACCENT
    line.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.25), Inches(12), Inches(0.6))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "🏗️  System Architecture"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # Architecture boxes
    boxes = [
        # (x, y, width, height, color, title, subtitle)
        (Inches(5.5), Inches(1.5), Inches(2.5), Inches(1.2), BLUE, "CLIENT", "Browser / User"),
        (Inches(5.5), Inches(3), Inches(2.5), Inches(1.2), ORANGE, "FLASK APP", "Python Web Server"),
        (Inches(2), Inches(4.8), Inches(2.8), Inches(1.2), GREEN, "MSSQL Database", "Blog Data"),
        (Inches(5.5), Inches(4.8), Inches(2.5), Inches(1.2), ACCENT, "Templates", "Jinja2 HTML"),
        (Inches(8.5), Inches(4.8), Inches(2.8), Inches(1.2), PINK, "Static Files", "CSS / Images"),
    ]
    
    for x, y, w, h, color, title_text, sub_text in boxes:
        # Box
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
        box.fill.solid()
        box.fill.fore_color.rgb = color
        box.line.fill.background()
        box.adjustments[0] = 0.15
        
        # Title text
        text_box = slide.shapes.add_textbox(x, y + Inches(0.15), w, Inches(0.5))
        tf = text_box.text_frame
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER
        
        # Subtitle text
        sub_box = slide.shapes.add_textbox(x, y + Inches(0.6), w, Inches(0.4))
        tf = sub_box.text_frame
        p = tf.paragraphs[0]
        p.text = sub_text
        p.font.size = Pt(12)
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER
    
    # Arrows (using lines with arrowheads)
    arrows = [
        # (x1, y1, x2, y2)
        (Inches(6.75), Inches(2.7), Inches(6.75), Inches(3)),  # Client -> Flask
        (Inches(5.5), Inches(3.6), Inches(3.4), Inches(4.8)),   # Flask -> Database
        (Inches(6.75), Inches(4.2), Inches(6.75), Inches(4.8)), # Flask -> Templates
        (Inches(8), Inches(3.6), Inches(9.9), Inches(4.8)),    # Flask -> Static
    ]
    
    for x1, y1, x2, y2 in arrows:
        arrow = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x1, y1, x2, y2)
        arrow.line.color.rgb = WHITE
        arrow.line.width = Pt(2)
    
    # Legend
    legend_items = [
        (BLUE, "Frontend"),
        (ORANGE, "Backend"),
        (GREEN, "Database"),
        (PINK, "Assets"),
    ]
    
    for i, (color, label) in enumerate(legend_items):
        x = Inches(0.5 + i * 2.5)
        box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, Inches(6.5), Inches(0.3), Inches(0.3))
        box.fill.solid()
        box.fill.fore_color.rgb = color
        box.line.fill.background()
        
        text = slide.shapes.add_textbox(x + Inches(0.4), Inches(6.45), Inches(2), Inches(0.4))
        tf = text.text_frame
        p = tf.paragraphs[0]
        p.text = label
        p.font.size = Pt(14)
        p.font.color.rgb = GRAY
    
    return slide

def add_image_placeholder_slide(prs, title, description, icon="🖼️"):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK_BG
    bg.line.fill.background()
    
    # Header
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1))
    header.fill.solid()
    header.fill.fore_color.rgb = CARD_BG
    header.line.fill.background()
    
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(1), prs.slide_width, Inches(0.08))
    line.fill.solid()
    line.fill.fore_color.rgb = ACCENT
    line.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.25), Inches(12), Inches(0.6))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = f"{icon}  {title}"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # Image placeholder box
    img_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2), Inches(1.5), Inches(9.333), Inches(4.5))
    img_box.fill.solid()
    img_box.fill.fore_color.rgb = CARD_BG
    img_box.line.color.rgb = ACCENT_LIGHT
    img_box.line.width = Pt(3)
    img_box.line.dash_style = 2  # Dashed
    img_box.adjustments[0] = 0.05
    
    # Placeholder text
    placeholder = slide.shapes.add_textbox(Inches(2), Inches(3.2), Inches(9.333), Inches(1))
    tf = placeholder.text_frame
    p = tf.paragraphs[0]
    p.text = "📷  INSERT IMAGE HERE"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = ACCENT_LIGHT
    p.alignment = PP_ALIGN.CENTER
    
    # Description
    desc_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.2), Inches(12.333), Inches(1))
    tf = desc_box.text_frame
    p = tf.paragraphs[0]
    p.text = description
    p.font.size = Pt(16)
    p.font.color.rgb = GRAY
    p.alignment = PP_ALIGN.CENTER
    
    return slide

def add_tech_stack_visual(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK_BG
    bg.line.fill.background()
    
    # Header
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1))
    header.fill.solid()
    header.fill.fore_color.rgb = CARD_BG
    header.line.fill.background()
    
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(1), prs.slide_width, Inches(0.08))
    line.fill.solid()
    line.fill.fore_color.rgb = ACCENT
    line.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.25), Inches(12), Inches(0.6))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "🛠️  Technology Stack"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # Tech stack items with icons
    tech_items = [
        ("🐍", "Python 3.7+", "Backend Framework", Inches(1), Inches(1.5)),
        ("🔥", "Flask", "Web Framework", Inches(4.5), Inches(1.5)),
        ("🗄️", "MSSQL", "Database", Inches(8), Inches(1.5)),
        ("🔗", "pyodbc", "DB Connector", Inches(1), Inches(3.2)),
        ("🎨", "HTML/CSS", "Frontend", Inches(4.5), Inches(3.2)),
        ("📄", "Jinja2", "Templates", Inches(8), Inches(3.2)),
        ("🔒", "Werkzeug", "Security", Inches(1), Inches(4.9)),
        ("🌐", "ODBC 17", "Driver", Inches(4.5), Inches(4.9)),
        ("⚡", "Git", "Version Control", Inches(8), Inches(4.9)),
    ]
    
    for icon, name, desc, x, y in tech_items:
        # Card
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Inches(3.2), Inches(1.4))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = ACCENT
        card.line.width = Pt(1)
        card.adjustments[0] = 0.1
        
        # Icon
        icon_box = slide.shapes.add_textbox(x + Inches(0.1), y + Inches(0.2), Inches(0.6), Inches(0.6))
        tf = icon_box.text_frame
        p = tf.paragraphs[0]
        p.text = icon
        p.font.size = Pt(32)
        p.alignment = PP_ALIGN.CENTER
        
        # Name
        name_box = slide.shapes.add_textbox(x + Inches(0.8), y + Inches(0.15), Inches(2.3), Inches(0.5))
        tf = name_box.text_frame
        p = tf.paragraphs[0]
        p.text = name
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = WHITE
        
        # Description
        desc_box = slide.shapes.add_textbox(x + Inches(0.8), y + Inches(0.6), Inches(2.3), Inches(0.5))
        tf = desc_box.text_frame
        p = tf.paragraphs[0]
        p.text = desc
        p.font.size = Pt(12)
        p.font.color.rgb = GRAY
    
    return slide

def add_feature_grid_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK_BG
    bg.line.fill.background()
    
    # Header
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1))
    header.fill.solid()
    header.fill.fore_color.rgb = CARD_BG
    header.line.fill.background()
    
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(1), prs.slide_width, Inches(0.08))
    line.fill.solid()
    line.fill.fore_color.rgb = ACCENT
    line.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.25), Inches(12), Inches(0.6))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "✨  Key Features"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # Feature cards in 2x3 grid
    features = [
        ("🔐", "Authentication", "Role-based login\nAdmin & Writer"),
        ("📝", "Blog Management", "Create, edit, delete\nposts easily"),
        ("🖼️", "Image Upload", "Cover images for\nrich content"),
        ("🎨", "Dark UI", "Modern glassmorphism\ndesign"),
        ("🗄️", "MSSQL Database", "Secure data storage\nwith MSSQL"),
        ("📱", "Responsive", "Works on all\ndevices"),
    ]
    
    positions = [
        (Inches(0.5), Inches(1.4)), (Inches(4.5), Inches(1.4)), (Inches(8.5), Inches(1.4)),
        (Inches(0.5), Inches(4)), (Inches(4.5), Inches(4)), (Inches(8.5), Inches(4)),
    ]
    
    colors = [ACCENT, GREEN, ORANGE, PINK, BLUE, ACCENT_LIGHT]
    
    for i, ((icon, title, desc), (x, y), color) in enumerate(zip(features, positions, colors)):
        # Card
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Inches(3.8), Inches(2.3))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = color
        card.line.width = Pt(2)
        card.adjustments[0] = 0.1
        
        # Color accent top bar
        accent_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(3.8), Inches(0.1))
        accent_bar.fill.solid()
        accent_bar.fill.fore_color.rgb = color
        accent_bar.line.fill.background()
        
        # Icon
        icon_box = slide.shapes.add_textbox(x + Inches(1.6), y + Inches(0.3), Inches(0.6), Inches(0.6))
        tf = icon_box.text_frame
        p = tf.paragraphs[0]
        p.text = icon
        p.font.size = Pt(40)
        p.alignment = PP_ALIGN.CENTER
        
        # Title
        title_box = slide.shapes.add_textbox(x, y + Inches(1), Inches(3.8), Inches(0.5))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER
        
        # Description
        desc_box = slide.shapes.add_textbox(x, y + Inches(1.5), Inches(3.8), Inches(0.7))
        tf = desc_box.text_frame
        p = tf.paragraphs[0]
        p.text = desc
        p.font.size = Pt(12)
        p.font.color.rgb = GRAY
        p.alignment = PP_ALIGN.CENTER
    
    return slide

def add_end_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK_BG
    bg.line.fill.background()
    
    # Decorative elements
    for i, (x, y, size, color) in enumerate([
        (Inches(-2), Inches(-2), Inches(6), ACCENT),
        (Inches(10), Inches(5), Inches(5), PINK),
        (Inches(5), Inches(-1), Inches(3), BLUE),
    ]):
        circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, size, size)
        circle.fill.solid()
        circle.fill.fore_color.rgb = color
        circle.fill.transparency = 0.85
        circle.line.fill.background()
    
    # Center card
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2.5), Inches(2), Inches(8.333), Inches(3.5))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = ACCENT
    card.line.width = Pt(3)
    card.adjustments[0] = 0.15
    
    # Thank you text
    text_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.8), Inches(12.333), Inches(1))
    tf = text_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Thank You!"
    p.font.size = Pt(60)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(12.333), Inches(0.8))
    tf = sub_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Questions & Discussion"
    p.font.size = Pt(28)
    p.font.color.rgb = ACCENT_LIGHT
    p.alignment = PP_ALIGN.CENTER
    
    return slide

# ===== BUILD PRESENTATION =====

# Slide 1: Title
add_title_slide(prs, "NEXUS CMS", "A Modern Content Management System")

# Slide 2: What is Nexus CMS
add_content_slide(prs, "What is Nexus CMS?", [
    "Modern, fast & beautiful Content Management System",
    "Built with Python Flask & Microsoft SQL Server",
    "Dark-themed glassmorphism UI design",
    "Role-based access: Admin & Writer",
    "Full CRUD operations for blog management",
    "Image upload support for rich content",
    "Session-based secure authentication"
], "📋")

# Slide 3: Visual Tech Stack
add_tech_stack_visual(prs)

# Slide 4: System Architecture
add_architecture_slide(prs)

# Slide 5: Feature Grid
add_feature_grid_slide(prs)

# Slide 6: Database Architecture
add_content_slide(prs, "Database Architecture", [
    "Posts Table: id, title, content, image_path, created_at",
    "Admins Table: Pre-configured admin accounts (kushal/1213)",
    "Writers Table: Multiple writer registration support",
    "Auto Table Creation: Database initializes on first run",
    "Parameterized Queries: SQL injection protection",
    "Auto Timestamps: GETDATE() on post creation"
], "🗄️")

# Slide 7: UI/UX Design
add_image_placeholder_slide(prs, "UI/UX Design", 
    "Screenshot: Dark theme homepage with glassmorphism cards and post grid layout",
    "🎨")

# Slide 8: User Roles
add_content_slide(prs, "User Roles & Permissions", [
    "ADMIN: Full system control, create/delete posts, manage content",
    "WRITER: Create & publish posts, upload images, self-registration",
    "PUBLIC: View all blog posts, read-only access",
    "Session Management: Secure role verification on every route",
    "Dashboard Access: Role-based redirection after login",
    "Password Protection: Authentication required for all admin actions"
], "👥")

# Slide 9: Security Implementation
add_content_slide(prs, "Security Features", [
    "Session-based authentication with Flask secret keys",
    "Role verification on all protected routes",
    "SQL injection protection via parameterized queries",
    "Secure file uploads with Werkzeug validation",
    "Route protection with automatic redirects",
    "Trusted Connection to MSSQL database"
], "🔒")

# Slide 10: Application Workflow
add_content_slide(prs, "Application Workflow", [
    "1. Database auto-initializes on startup",
    "2. User authenticates via login portals",
    "3. Role-based dashboard access granted",
    "4. Create posts with images & content",
    "5. Posts instantly visible on homepage",
    "6. Admins can delete outdated content"
], "🔄")

# Slide 11: Setup & Deployment
add_content_slide(prs, "Setup & Deployment", [
    "Prerequisites: Python 3.7+, MSSQL, ODBC Driver 17",
    "Configure CONNECTION_STRING in app.py for your server",
    "Install: pip install -r requirements.txt",
    "Run: python app.py (starts on port 5000)",
    "Access: http://127.0.0.1:5000",
    "Default: Admin kushal / 1213"
], "🚀")

# Slide 12: Future Enhancements
add_content_slide(prs, "Future Enhancements", [
    "Password hashing with bcrypt for enhanced security",
    "Post editing functionality for content updates",
    "Categories & tags for content organization",
    "Full-text search across all blog posts",
    "Comments system for reader engagement",
    "REST API for mobile application support"
], "🔮")

# Slide 13: Demo Screenshot
add_image_placeholder_slide(prs, "Live Demo", 
    "Screenshot: Admin Dashboard showing post management interface with dark theme",
    "💻")

# Slide 14: Thank You
add_end_slide(prs)

# Save
prs.save('Nexus_CMS_Enhanced_Presentation.pptx')
print("=" * 60)
print("✅ ENHANCED PRESENTATION CREATED!")
print("=" * 60)
print("📁 File: Nexus_CMS_Enhanced_Presentation.pptx")
print("\n🎨 ENHANCED FEATURES:")
print("   • 14 professionally designed slides")
print("   • Architecture diagram with boxes & arrows")
print("   • Visual tech stack with icons")
print("   • Feature grid with 6 cards")
print("   • Image placeholders for screenshots")
print("   • Dark theme with accent colors")
print("   • Gradient backgrounds & decorative shapes")
print("   • Rounded corners & modern UI elements")
print("\n📸 ADD YOUR SCREENSHOTS:")
print("   Slide 7: UI/UX Screenshot")
print("   Slide 13: Demo Screenshot")
print("=" * 60)
