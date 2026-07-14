import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def create_report():
    doc = docx.Document()
    
    # Page Setup - Margins (1 inch on all sides)
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Styling helper functions
    def add_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(60)
        p.paragraph_format.space_after = Pt(12)
        run = p.add_run(text)
        run.font.name = 'Georgia'
        run.font.size = Pt(28)
        run.font.bold = True
        run.font.color.rgb = RGBColor(34, 139, 34) # Forest Green
        return p

    def add_subtitle(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(40)
        run = p.add_run(text)
        run.font.name = 'Georgia'
        run.font.size = Pt(14)
        run.font.italic = True
        run.font.color.rgb = RGBColor(100, 100, 100)
        return p

    def add_student_info_table():
        table = doc.add_table(rows=8, cols=2)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        
        # Set column widths
        table.columns[0].width = Inches(2.2)
        table.columns[1].width = Inches(3.8)
        
        info = [
            ("Project Name", "E-Commerce Website (Organic Farm Portal)"),
            ("Student Name", "Mohammad Tamjid Hossain"),
            ("Roll No", "777315"),
            ("Registration No", "1502293241"),
            ("Semester", "7th Semester"),
            ("Department", "Computer Technology"),
            ("Institute", "Moulvibazar Polytechnic Institute"),
            ("Program", "Diploma in Engineering")
        ]
        
        for i, (label, val) in enumerate(info):
            row = table.rows[i]
            
            # Label cell
            cell_lbl = row.cells[0]
            p_lbl = cell_lbl.paragraphs[0]
            p_lbl.paragraph_format.space_after = Pt(6)
            run_lbl = p_lbl.add_run(label)
            run_lbl.font.name = 'Arial'
            run_lbl.font.size = Pt(11)
            run_lbl.font.bold = True
            run_lbl.font.color.rgb = RGBColor(80, 80, 80)
            
            # Value cell
            cell_val = row.cells[1]
            p_val = cell_val.paragraphs[0]
            p_val.paragraph_format.space_after = Pt(6)
            run_val = p_val.add_run(val)
            run_val.font.name = 'Arial'
            run_val.font.size = Pt(11)
            if label in ["Project Name", "Student Name"]:
                run_val.font.bold = True
                run_val.font.color.rgb = RGBColor(34, 139, 34) # Green Forest
            else:
                run_val.font.color.rgb = RGBColor(60, 60, 60)

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(24)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Georgia'
        run.font.size = Pt(18)
        run.font.bold = True
        run.font.color.rgb = RGBColor(34, 139, 34) # Forest Green
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(16)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Georgia'
        run.font.size = Pt(13)
        run.font.bold = True
        run.font.color.rgb = RGBColor(139, 69, 19) # Saddle Brown
        return p

    def add_body(text, bold_prefix=None):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            run_b = p.add_run(bold_prefix)
            run_b.font.name = 'Arial'
            run_b.font.size = Pt(10.5)
            run_b.font.bold = True
            run_b.font.color.rgb = RGBColor(50, 50, 50)
        run = p.add_run(text)
        run.font.name = 'Arial'
        run.font.size = Pt(10.5)
        run.font.color.rgb = RGBColor(60, 60, 60)
        return p

    def add_bullet(text, bold_prefix=None, level=0):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.left_indent = Inches(0.25 * (level + 1))
        if bold_prefix:
            run_b = p.add_run(bold_prefix)
            run_b.font.name = 'Arial'
            run_b.font.size = Pt(10.5)
            run_b.font.bold = True
            run_b.font.color.rgb = RGBColor(50, 50, 50)
        run = p.add_run(text)
        run.font.name = 'Arial'
        run.font.size = Pt(10.5)
        run.font.color.rgb = RGBColor(60, 60, 60)
        return p

    def add_callout(speaker_notes_text, slide_title=""):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.5)
        p.paragraph_format.right_indent = Inches(0.5)
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(12)
        
        # XML Shading for beautiful green bg callout
        shading = OxmlElement('w:shd')
        shading.set(qn('w:val'), 'clear')
        shading.set(qn('w:color'), 'auto')
        shading.set(qn('w:fill'), 'F0F8F0') # very light soft mint/sage green background
        p._p.get_or_add_pPr().append(shading)
        
        run_tag = p.add_run(f"Presentation Note [{slide_title}] - Speaker Script:\n")
        run_tag.font.name = 'Arial'
        run_tag.font.size = Pt(10)
        run_tag.font.bold = True
        run_tag.font.color.rgb = RGBColor(34, 110, 34)
        
        run_notes = p.add_run(f'“{speaker_notes_text}”')
        run_notes.font.name = 'Arial'
        run_notes.font.size = Pt(10)
        run_notes.font.italic = True
        run_notes.font.color.rgb = RGBColor(50, 90, 50)
        return p

    # --- COVER PAGE ---
    add_title("PROJECT REPORT")
    add_subtitle("Design and Development of 'Organic' - A Modern E-Commerce Portal")
    
    # Adding divider and table spacer
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(40)
    
    add_student_info_table()
    
    doc.add_page_break()

    # --- SECTION 1 ---
    add_h1("1. Executive Summary")
    add_body("The 'Organic' web application is a high-performance, modern, and visually premium frontend landing page designed for an organic farming, gardening, and agriculture business. The project demonstrates the implementation of modern responsive web design standards using semantic HTML5, utility-first styling with Tailwind CSS, and custom graphic resources. This report provides a detailed overview of the system architecture, design decisions, feature breakdown, and codebase analysis, followed by a presentation guide designed to facilitate an academic defense of the project.")

    # --- SECTION 2 ---
    add_h1("2. Introduction")
    add_h2("2.1 Project Overview")
    add_body("Sustainable agriculture and direct-to-consumer organic foods are witnessing massive demand. The 'Organic' portal bridges the gap between local farming operations and consumers seeking fresh, chemical-free produce. The website is built to act as a digital identity for local farms, showcasing their organic certifications, fresh products, expert team, and facilitating customer queries.")
    
    add_h2("2.2 Objectives")
    add_bullet("Design an interface that feels premium, professional, and visually engaging.", "Aesthetic Excellence: ")
    add_bullet("Ensure seamless compatibility across mobile devices, tablets, laptops, and ultra-wide screens.", "Responsive Usability: ")
    add_bullet("Construct clean, maintainable, and reusable HTML structures using class utility guidelines.", "Component Modularity: ")
    add_bullet("Establish easy-to-use pathways for shopping and submitting queries.", "Customer Interaction: ")

    add_h2("2.3 Scope of the Project")
    add_body("The current scope covers a fully interactive responsive landing page, complete with a navigation system, product grid with hover-state effects, team list, interactive quote system, testimonial cards, award displays, and a functional lead-capture form.")

    doc.add_page_break()

    # --- SECTION 3 ---
    add_h1("3. System Architecture & Technology Stack")
    add_body("The web portal is built on a clean three-tiered frontend architecture that ensures instant loading times, structural search-engine optimization, and visual fluidness on all browsers.")
    
    add_h2("3.1 Technology Selection")
    add_bullet("Used as the structural backbone, leveraging semantic elements like <header>, <nav>, <section>, <article>, <aside>, and <footer> for improved SEO and accessibility.", "HTML5: ")
    add_bullet("Used as the styling engine. The utility-first framework allows for rapid development, precise spacing control, responsive design breakpoints, and rich hover transitions.", "Tailwind CSS: ")
    add_bullet("Imported 'Playfair Display' for elegant, editorial-style headings and 'Montserrat' for clear, robust body text.", "Google Fonts API: ")
    add_bullet("Integrated for high-quality, lightweight, and scalable vector icons for call-to-actions, social media, and navigation indicators.", "Font Awesome & Material Icons: ")
    
    add_h2("3.2 Frontend Architecture")
    add_body("The client-side environment runs natively in modern web browsers. Structural CSS assets are pulled asynchronously, while Tailwind class bindings are processed locally, ensuring extremely lightweight page size and rapid Time-to-First-Paint (TTFP).")

    # --- SECTION 4 ---
    add_h1("4. Design Aesthetics & UI/UX Decisions")
    add_h2("4.1 Typography")
    add_body("Two contrasting fonts are used to create a strong typographic hierarchy:")
    add_bullet("Playfair Display (Serif) - It evokes a rustic, established, organic, and premium feel. It is used for all prominent section headers.", "Headings: ")
    add_bullet("Montserrat (Sans-serif) - Known for its geometric readability, ensuring clean, legible text blocks for descriptions and list items.", "Body Text: ")
    
    add_h2("4.2 Color Palette")
    add_body("The color system is selected carefully to represent agriculture, health, and vibrancy:")
    add_bullet("bg-lime-500 (Lime Green): Represents growth, nature, fresh vegetables, and vitality (Primary Theme Color).", "Primary Green: ")
    add_bullet("bg-orange-500 (Orange/Amber): Represents sun, harvest, fresh fruits, and acts as the accent color for action buttons (CTAs) and pricing.", "Accent Orange: ")
    add_bullet("text-gray-800 (Charcoal Grey): Offers high contrast readability for text, avoiding harsh default black.", "Neutral Text: ")
    add_bullet("alternating background block grids to give visual separation and reduce cognitive load.", "Soft Background: ")
    
    add_h2("4.3 Responsive Design Approach")
    add_body("The website uses Tailwind’s mobile-first responsive modifiers:")
    add_bullet("Stacked layouts, large touch targets, simplified navigations.", "Mobile (Default): ")
    add_bullet("2-column grids for products and team members.", "Tablet (md): ")
    add_bullet("Full horizontal navigation, multi-column grids (up to 6 columns for product display), side-by-side about section with off-center graphical accents.", "Desktop (lg/xl): ")

    doc.add_page_break()

    # --- SECTION 5 ---
    add_h1("5. Key Features & Section Breakdown")
    
    add_h2("5.1 Navigation Header & Top Info Bar")
    add_body("Organizes social media links (Pinterest, Instagram, Google+, Twitter, Facebook, Dribbble) on the left, an aesthetic centralized 'Organic' wordmark, and structured contact parameters (Address, Phone Number, Operating Hours) with matching icons on the right. The navigation bar features smooth transitions and active links.")
    
    add_h2("5.2 'We Grow Best Food' Feature Section")
    add_body("A grid-based comparison listing key value propositions: Fresh, Healthy, Eco-Friendly, Tasty, Yummy, and Premium. It features an off-center layered graphical card layout, creating a modern dimensional aesthetic.")
    
    add_h2("5.3 'Our Grown Up Plants' Product Catalog")
    add_body("Features a responsive grid of items showing organic produce (Strawberry, Tomatoes, Paprika, Kiwi, Potatoes, Peaches). Product cards feature active hover states (shadow transitions, scale animations) and CTA buttons.")
    
    add_h2("5.4 Testimonial & Social Proof Section")
    add_body("Displays reviews from happy customers, styled with large quote elements, review subheadings, and overlapping circular user photos to establish brand credibility.")
    
    add_h2("5.5 Team Profile Showcase")
    add_body("Introduces agricultural experts (Greg Doe, John Doe, Marry Doe, Lisa Doe) behind farming operations, equipped with roles, profile layouts, and social navigation links.")
    
    add_h2("5.6 Interactive Lead Generation / Query Form")
    add_body("A split-screen section. The left column holds a deep Lime-Green card highlighting contact details with large icons, while the right holds an interactive client inquiry form on an overlay background graphic.")
    
    add_h2("5.7 Achievements & Footer")
    add_body("Highlights awards (Certified Organic, Farm Fresh, Eco Friendly, Natural Quality, Green Award) using vector icons. The footer is divided into four columns containing an about widget, latest blog logs, main site navigation, and useful user links.")

    # --- SECTION 6 ---
    add_h1("6. Code Implementation Highlights")
    add_body("The implementation uses clean HTML elements and utility classes. The product grid structure below highlights how responsiveness is handled without custom media queries:")
    
    p_code = doc.add_paragraph()
    p_code.paragraph_format.left_indent = Inches(0.4)
    p_code.paragraph_format.space_before = Pt(6)
    p_code.paragraph_format.space_after = Pt(8)
    
    # XML Shading for code box
    shading = OxmlElement('w:shd')
    shading.set(qn('w:val'), 'clear')
    shading.set(qn('w:color'), 'auto')
    shading.set(qn('w:fill'), 'F5F5F5') # light grey background
    p_code._p.get_or_add_pPr().append(shading)
    
    code_text = (
        '<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-6 gap-8">\n'
        '  <!-- Product Card -->\n'
        '  <article class="group text-center bg-white p-6 rounded-xl shadow-sm hover:shadow-xl transition">\n'
        '    <img src="./assets/strobery.jpg" alt="Strawberry" class="group-hover:scale-105 transition">\n'
        '    <h3 class="mt-6 text-2xl font-serif">Strawberry</h3>\n'
        '    <p class="mt-3 text-amber-500 text-3xl font-light">$31.00</p>\n'
        '    <button class="mt-6 px-8 py-3 border rounded-full hover:bg-lime-600 hover:text-white transition">\n'
        '      Add To Cart\n'
        '    </button>\n'
        '  </article>\n'
        '</div>'
    )
    run_code = p_code.add_run(code_text)
    run_code.font.name = 'Consolas'
    run_code.font.size = Pt(9)
    run_code.font.color.rgb = RGBColor(50, 50, 50)

    doc.add_page_break()

    # --- SECTION 7 ---
    add_h1("7. Presentation Slide Deck Outline")
    add_body("Below is the slide-by-slide structure, visuals recommendation, and complete presentation script designed for your academic defense.")
    
    add_h2("Slide 1: Cover Slide")
    add_bullet("Project Title ('E-Commerce Website - Organic Farm Portal'), Student Name (Mohammad Tamjid Hossain), Roll (777315), Registration (1502293241), Computer Technology, Moulvibazar Polytechnic Institute.", "Visuals: ")
    add_callout(
        "Good morning, honorable teacher. I am Mohammad Tamjid Hossain. Today, I am excited to present my class project, which is an E-Commerce Website. This is a modern, responsive web application designed for an organic farm and agriculture business. I will walkthrough its design architecture, technologies, and implementation details.",
        "Slide 1"
    )
    
    add_h2("Slide 2: Project Background & Objective")
    add_bullet("Demand for organic food; need for farms to connect directly with online consumers.", "Visuals: ")
    add_callout(
        "The objective of this project is to solve a real-world problem: helping organic farms build digital presence and display their products directly. The layout focuses on high visual appeal to attract organic shoppers, using modern web standards to build credibility.",
        "Slide 2"
    )
    
    add_h2("Slide 3: Technology Stack & Architecture")
    add_bullet("Logos for HTML5, Tailwind CSS, Google Fonts, and Font Awesome.", "Visuals: ")
    add_callout(
        "For this project, I used a modern frontend stack. HTML5 provides semantic structure, which improves SEO. For styling, I implemented Tailwind CSS, which allowed me to build custom components efficiently. I integrated Google Fonts for custom typography and Font Awesome for vector iconography.",
        "Slide 3"
    )
    
    add_h2("Slide 4: Typography & Color Palette")
    add_bullet("Colors swatches of Lime Green, Accent Orange, Charcoal; samples of Georgia & Montserrat.", "Visuals: ")
    add_callout(
        "Design aesthetics are crucial for an organic brand. I chose Lime Green as the primary color to represent nature and health, and Orange as an accent color for action buttons like pricing and 'Add to Cart'. I paired the elegant serif font Playfair Display for headings with the highly readable Montserrat font for body text.",
        "Slide 4"
    )
    
    add_h2("Slide 5: Core Features & Demo Showcase")
    add_bullet("Annotated highlights of navigation, product catalog, testimonials, and contact form.", "Visuals: ")
    add_callout(
        "The application consists of seven distinct sections. The header displays navigation and crucial contact details. The feature grid displays value propositions. The products showcase includes an active hover zoom animation on the cards. We also showcase a verified team, customer testimonials, certificates of award, and an interactive contact query form.",
        "Slide 5"
    )
    
    add_h2("Slide 6: Layout Responsiveness")
    add_bullet("Grid layout adapting columns from mobile viewports to desktop wide layouts.", "Visuals: ")
    add_callout(
        "Responsiveness is fully supported. On mobile devices, columns stack vertically for vertical scrolling. On medium screens, elements adapt to two-column grids. On desktop screens, it expands into multi-column and side-by-side card sections. This ensures an optimal user experience across all devices.",
        "Slide 6"
    )
    
    add_h2("Slide 7: Conclusion & Future Upgrades")
    add_bullet("Core steps: database integration, payment gateway, backend order management.", "Visuals: ")
    add_callout(
        "In conclusion, this project successfully implements a modern, premium design system. For future work, I plan to connect this frontend to a backend database like Node.js and MongoDB to manage product inventory dynamically, and integrate a payment gateway like Stripe to allow online checkout. Thank you, sir. I am now open to any questions.",
        "Slide 7"
    )

    doc.add_page_break()

    # --- SECTION 8 ---
    add_h1("8. Conclusion & Future Scope")
    add_body("The 'Organic' website demonstrates how utility-first CSS frameworks and semantic HTML can create highly interactive, visually beautiful, and fast-loading web layouts. The project meets all user experience and design benchmarks.")
    
    add_body("Future developments of the project will focus on:")
    add_bullet("Pulling products dynamically from an API database.", "1. Dynamic Database Integration: ")
    add_bullet("Using JavaScript state management to allow users to add items, view totals, and check out.", "2. Shopping Cart Functionality: ")
    add_bullet("Letting farmers add/remove products and inspect inquiries from the database.", "3. Admin Dashboard: ")

    doc.save("Project_Report.docx")
    print("Report generated successfully!")

if __name__ == "__main__":
    create_report()
