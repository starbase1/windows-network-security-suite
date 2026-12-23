import os
from PIL import Image, ImageDraw, ImageFont

# ==============================================================================
# CONFIGURATION (FULL HD 1920x1080)
# ==============================================================================
WIDTH, HEIGHT = 1920, 1080
OUTPUT_DIR = "assets"

# Modern Dark Cyber Theme Colors
BG_DARK = (13, 17, 23)         # GitHub Dark Background
CARD_BG = (22, 27, 34)         # Card Container
CARD_BORDER = (48, 54, 61)     # Subtle Border
ACCENT_BLUE = (56, 139, 253)   # Primary Highlight
ACCENT_GREEN = (46, 160, 67)   # Success / Active
ACCENT_RED = (248, 81, 73)     # Security / Alert
ACCENT_PURPLE = (163, 113, 247)# Dual Edition / C-Binary
TEXT_MAIN = (240, 246, 252)    # Bright White Text
TEXT_MUTED = (139, 148, 158)   # Secondary Text

def get_font(size: int, bold: bool = False):
    """Loads clean Windows system fonts (Segoe UI / Consolas) with fallback."""
    font_paths = [
        "C:\\Windows\\Fonts\\segoeuib.ttf" if bold else "C:\\Windows\\Fonts\\segoeui.ttf",
        "C:\\Windows\\Fonts\\arialbd.ttf" if bold else "C:\\Windows\\Fonts\\arial.ttf",
    ]
    for path in font_paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def draw_rounded_card(draw, box, fill=CARD_BG, outline=CARD_BORDER, radius=20, width=2):
    """Draws a sleek rounded rectangle card."""
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

def draw_header(draw, title: str, subtitle: str, badge_text: str, badge_color=ACCENT_BLUE):
    """Renders the consistent top banner across all Full HD slides."""
    draw.rectangle([0, 0, WIDTH, 140], fill=(18, 23, 30))
    draw.line([0, 140, WIDTH, 140], fill=CARD_BORDER, width=2)

    title_font = get_font(44, bold=True)
    sub_font = get_font(22, bold=False)
    badge_font = get_font(20, bold=True)

    draw.text((70, 32), title, font=title_font, fill=TEXT_MAIN)
    draw.text((70, 88), subtitle, font=sub_font, fill=TEXT_MUTED)

    # Top-right resolution/category badge
    badge_box = [WIDTH - 340, 45, WIDTH - 70, 95]
    draw_rounded_card(draw, badge_box, fill=badge_color, outline=badge_color, radius=12)
    draw.text((WIDTH - 315, 57), badge_text, font=badge_font, fill=(255, 255, 255))

def wrap_text(draw, text: str, font, max_width: int) -> list[str]:
    """Wraps text cleanly to fit inside cards."""
    words = text.split()
    lines, current = [], []
    for word in words:
        test = " ".join(current + [word])
        if draw.textlength(test, font=font) <= max_width:
            current.append(word)
        else:
            lines.append(" ".join(current))
            current = [word]
    if current:
        lines.append(" ".join(current))
    return lines

# ==============================================================================
# IMAGE 1: CORE FEATURES SHOWCASE (1920x1080)
# ==============================================================================
def create_features_image():
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_DARK)
    draw = ImageDraw.Draw(img)

    draw_header(
        draw,
        "Windows NetGuard Security & Monitoring Suite",
        "All-in-One Real-Time Telemetry, Bandwidth Tracker & Automated Intrusion Prevention (IPS)",
        "FULL HD  |  1920x1080",
        ACCENT_BLUE,
    )

    features = [
        (
            "1. Running & Listening Ports",
            "Scans all active TCP LISTEN and UDP sockets in real time, mapping every open port directly to its owning Windows executable (.exe) and Process ID (PID).",
            ACCENT_BLUE,
        ),
        (
            "2. Live Network Activity Feed",
            "Continuously refreshes ESTABLISHED connections, displaying local IPs, remote destinations, socket states, and active background programs.",
            ACCENT_BLUE,
        ),
        (
            "3. Live Bandwidth Speed Tracker",
            "Measures exact download & upload speeds (KB/s & MB/s) per network adapter (Wi-Fi, Ethernet, VPN) alongside active process I/O rankings.",
            ACCENT_GREEN,
        ),
        (
            "4. Automated Port Guard (IPS)",
            "Automatically blocks ports via Windows Defender Firewall when untrusted processes open listening ports or blacklisted IPs connect. Includes Dry-Run testing.",
            ACCENT_RED,
        ),
        (
            "5. Daily Rotating CSV Logger",
            "Exports periodic snapshots of adapter speeds, active connections, and open ports into structured daily CSV files (network_snapshot_YYYY-MM-DD.csv).",
            ACCENT_GREEN,
        ),
        (
            "6. Dual-Edition & 5-Strike Lockout",
            "Compiles into native C binaries (Local & Admin editions) with separate SHA-256 Auth Codes and automatic binary self-destruct after 5 failed logins.",
            ACCENT_PURPLE,
        ),
    ]

    card_title_font = get_font(28, bold=True)
    card_body_font = get_font(21, bold=False)

    cols, rows = 3, 2
    margin_x, margin_y = 70, 190
    gap_x, gap_y = 40, 45
    card_w = (WIDTH - (2 * margin_x) - ((cols - 1) * gap_x)) // cols
    card_h = (HEIGHT - margin_y - 70 - ((rows - 1) * gap_y)) // rows

    for idx, (f_title, f_desc, color) in enumerate(features):
        r = idx // cols
        c = idx % cols
        x1 = margin_x + c * (card_w + gap_x)
        y1 = margin_y + r * (card_h + gap_y)
        x2 = x1 + card_w
        y2 = y1 + card_h

        draw_rounded_card(draw, [x1, y1, x2, y2], fill=CARD_BG, outline=CARD_BORDER, radius=18)
        # Colored top accent bar inside card
        draw.rounded_rectangle([x1 + 25, y1 + 25, x1 + 110, y1 + 33], radius=4, fill=color)
        draw.text((x1 + 25, y1 + 52), f_title, font=card_title_font, fill=TEXT_MAIN)

        lines = wrap_text(draw, f_desc, card_body_font, card_w - 50)
        for line_i, line in enumerate(lines):
            draw.text((x1 + 25, y1 + 110 + (line_i * 34)), line, font=card_body_font, fill=TEXT_MUTED)

    out_path = os.path.join(OUTPUT_DIR, "01_app_features_fullhd.png")
    img.save(out_path, "PNG")
    print(f"[SAVED] {out_path}")

# ==============================================================================
# IMAGE 2: WHY USE THIS APPLICATION (IMPORTANCE & BENEFITS)
# ==============================================================================
def create_why_use_image():
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_DARK)
    draw = ImageDraw.Draw(img)

    draw_header(
        draw,
        "Why Use Windows NetGuard Suite?",
        "Key Security, Visibility & Operational Advantages Over Standard Built-In Windows Tools",
        "VALUE & IMPORTANCE",
        ACCENT_GREEN,
    )

    reasons = [
        (
            "Instant Visibility Into Hidden Background Traffic",
            "Windows Task Manager hides individual port bindings and remote IPs. NetGuard immediately exposes which exact .exe is listening on every port and where it connects.",
            ACCENT_BLUE,
        ),
        (
            "Zero-Latency Automated Intrusion Prevention (IPS)",
            "Instead of discovering unauthorized ports hours later, the Auto-Guard engine blocks untrusted listening processes and malicious remote IPs in under 1.5 seconds.",
            ACCENT_RED,
        ),
        (
            "Safe Role Separation (Local vs. Admin Editions)",
            "Standard users can monitor bandwidth and export CSV diagnostics using NetGuard_Local.exe without UAC prompts or risking accidental firewall changes.",
            ACCENT_PURPLE,
        ),
        (
            "Audit-Ready Historical Telemetry & Anti-Tamper Security",
            "Daily rotating CSV logs provide a complete forensic trail for troubleshooting spikes, while native C compilation and 5-strike self-destruct protect against unauthorized access.",
            ACCENT_GREEN,
        ),
    ]

    num_font = get_font(36, bold=True)
    title_font = get_font(28, bold=True)
    body_font = get_font(22, bold=False)

    start_y = 185
    box_h = 190
    gap = 28

    for idx, (r_title, r_desc, color) in enumerate(reasons):
        y1 = start_y + idx * (box_h + gap)
        y2 = y1 + box_h
        draw_rounded_card(draw, [70, y1, WIDTH - 70, y2], fill=CARD_BG, outline=CARD_BORDER, radius=18)

        # Number badge on left
        badge_x1, badge_y1 = 105, y1 + 45
        draw_rounded_card(draw, [badge_x1, badge_y1, badge_x1 + 95, badge_y1 + 95], fill=color, outline=color, radius=16)
        draw.text((badge_x1 + 26, badge_y1 + 24), f"0{idx + 1}", font=num_font, fill=(255, 255, 255))

        draw.text((235, y1 + 32), r_title, font=title_font, fill=TEXT_MAIN)
        lines = wrap_text(draw, r_desc, body_font, WIDTH - 350)
        for l_i, line in enumerate(lines):
            draw.text((235, y1 + 82 + (l_i * 34)), line, font=body_font, fill=TEXT_MUTED)

    out_path = os.path.join(OUTPUT_DIR, "02_why_use_importance_fullhd.png")
    img.save(out_path, "PNG")
    print(f"[SAVED] {out_path}")

# ==============================================================================
# IMAGE 3: OPERATIONAL WORKFLOW MAP (HOW TO OPERATE)
# ==============================================================================
def create_operation_map_image():
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_DARK)
    draw = ImageDraw.Draw(img)

    draw_header(
        draw,
        "Operational Workflow Map: How to Use NetGuard",
        "Step-by-Step Execution Guide from Authentication to Safe Dry-Run & Live Firewall Enforcement",
        "USER OPERATION MAP",
        ACCENT_PURPLE,
    )

    steps = [
        ("STEP 1", "Launch Edition", "Run NetGuard_Local.exe (Read-Only) or NetGuard_Admin.exe (UAC Admin).", ACCENT_BLUE),
        ("STEP 2", "Authenticate", "Enter edition SHA-256 Auth Code (5 failed tries triggers binary self-destruct).", ACCENT_RED),
