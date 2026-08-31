from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

# Create presentation
prs = Presentation()
prs.slide_width = Inches(10)
prs.slide_height = Inches(7.5)

# Define Strathmore blue & Instollar green
BLUE = RGBColor(25, 95, 165)
GREEN = RGBColor(99, 153, 34)
DARK_TEXT = RGBColor(45, 45, 45)
LIGHT_GRAY = RGBColor(240, 240, 240)

def add_title_slide(prs, title, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = BLUE
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.word_wrap = True
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    
    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(2))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.word_wrap = True
    p = subtitle_frame.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(24)
    p.font.color.rgb = RGBColor(200, 220, 240)

def add_content_slide(prs, title, content_list):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Title background bar
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(1))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = GREEN
    title_shape.line.color.rgb = GREEN
    
    # Title text
    title_frame = title_shape.text_frame
    title_frame.text = title
    p = title_frame.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.space_before = Pt(8)
    p.space_after = Pt(8)
    
    # Content
    content_box = slide.shapes.add_textbox(Inches(0.7), Inches(1.3), Inches(8.6), Inches(5.5))
    text_frame = content_box.text_frame
    text_frame.word_wrap = True
    
    for i, item in enumerate(content_list):
        if i > 0:
            text_frame.add_paragraph()
        p = text_frame.paragraphs[i]
        p.text = item
        p.font.size = Pt(18)
        p.font.color.rgb = DARK_TEXT
        p.space_after = Pt(12)
        p.level = 0

# SLIDE 1: Title
add_title_slide(prs, "Badilika Staff Quarters", "Solar PV System Design\nInstallHER Capstone Project | Strathmore University\nMay 2026")

# SLIDE 2: Executive Summary
add_content_slide(prs, "Executive Summary", [
    "• 10 × Jinko 620W panels (6.2 kW)",
    "• 2 strings × 5 panels (277.75V, 28.5A)",
    "• 51.2V, 500Ah Felicity LiFePO4 battery",
    "• 6kW Deye hybrid inverter-charger",
    "• Project Cost: KES 890,045",
    "• Monthly Savings: KES 12,655 (44% reduction)"
])

# SLIDE 3: Client Profile
add_content_slide(prs, "Client Profile & Objectives", [
    "• Client: Badilika Staff Quarters, Nairobi (6 units)",
    "• Current Bill: ~KES 28,671/month",
    "• Objective: Subsidize costs via solar + battery backup",
    "• Budget Ceiling: KES 2.5 million",
    "• Regulatory: KEBS & EPRA compliant"
])

# SLIDE 4: Load Analysis
add_content_slide(prs, "Load Analysis", [
    "• Residential loads (6 units): 15,060 Wh/day",
    "• Common areas: 1,390 Wh/day",
    "• Total daily demand: 16,450 Wh/day",
    "• Peak demand: 1.67 kW (evening)",
    "• Peak occurs when: Lights, fans, TVs, fridges, chargers + corridor lights + security floodlight operate together"
])

# SLIDE 5: PV Array Design
add_content_slide(prs, "PV Array Design", [
    "Panel Specs: Jinko Tiger Neo N-type 620W",
    "• Voc: 55.55V | Isc: 14.25A",
    "• 30-year linear power warranty (87.4% at year 30)",
    "",
    "Array Configuration: 2 strings × 5 panels",
    "• Total: 10 panels, 6.2 kW",
    "• Voltage: 277.75V | Current: 28.5A",
    "• Roof area: 27.95 m² (of 80 m² available)"
])

# SLIDE 6: Solar Generation
add_content_slide(prs, "Daily Solar Generation & Energy Balance", [
    "Raw PV output: 6,200W × 4 PSH = 24,800 Wh/day",
    "After derating (0.7) & efficiency (0.9) = 15,624 Wh/day AC",
    "",
    "Energy Flow:",
    "• Daytime (70%): Solar directly powers loads = 11,515 Wh",
    "• Excess solar charges battery = 4,109 Wh stored",
    "• Nighttime (30%): Battery supplies peak demand",
    "• Total daily offset: 15,624 Wh"
])

# SLIDE 7: Battery & Inverter
add_content_slide(prs, "Battery & Inverter Sizing", [
    "Battery: Felicity 51.2V, 500Ah LiFePO4",
    "• Capacity: 25.6 kWh | DoD: 80% (20 kWh usable)",
    "• Max charge/discharge: 135A | 10-year warranty",
    "",
    "Inverter: Deye SUN-6K-SG01LP1-US",
    "• Rated AC output: 6 kW (covers 1.67 kW peak demand)",
    "• Max DC input: 7.8 kW | Max efficiency: 97.6%",
    "• MPPT: 125-425V (✓ covers your 277.75V)"
])

# SLIDE 8: Cables & Protection
add_content_slide(prs, "Cable & Protection Design", [
    "Cable Sizing (all in concealed conduit):",
    "• PV string cables: 4mm² (14.25A per string)",
    "• Main PV cable: 4mm² (28.5A, 20m run)",
    "• Battery cables: 35mm² (135A max charging)",
    "",
    "Protection Devices:",
    "• DC MCB (PV): 40A, 500V-rated",
    "• Battery fuse: 150A, 100V DC gPV-rated",
    "• AC MCBs: 30A & 60A per circuit"
])

# SLIDE 9: Financial Analysis
add_content_slide(prs, "Financial Analysis – Monthly Savings", [
    "Current Bill (average): KES 28,671/month",
    "",
    "Solar System Offset:",
    "• Daily offset energy: 15.624 kWh",
    "• Daily savings: 15.624 × KES 27/kWh = KES 421.85",
    "• Monthly savings: KES 12,655",
    "",
    "Estimated New Bill: KES 16,016/month",
    "Cost Reduction: 44%"
])

# SLIDE 10: Bill of Quantities
add_content_slide(prs, "Bill of Quantities & Project Cost", [
    "Components (detailed BoQ): KES 638,045",
    "  • Panels, battery, inverter, cables, protection, conduit",
    "",
    "Labour (installation & commissioning): KES 200,000",
    "Transport & Site Preparation: KES 50,000",
    "",
    "TOTAL PROJECT COST: KES 890,045",
    "",
    "Suggested client price: KES 950,000 - 1,000,000"
])

# SLIDE 11: Benefits & Next Steps
add_content_slide(prs, "Key Benefits & Implementation", [
    "Benefits:",
    "✓ 44% monthly cost reduction",
    "✓ Energy independence (grid + solar + battery)",
    "✓ 2-day battery autonomy for critical loads",
    "✓ 30-year panel warranty | 10-year battery warranty",
    "✓ ~3.5 tons CO₂ offset annually",
    "",
    "Timeline: 4-week installation from approval"
])

# Save
prs.save('Badilika_Solar_Design.pptx')
print("✓ Presentation created: Badilika_Solar_Design.pptx")