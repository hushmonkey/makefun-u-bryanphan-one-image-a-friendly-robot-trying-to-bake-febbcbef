#!/usr/bin/env python3
"""
Tiny earnest kitchen robot dusted in flour, proudly holding a hilariously lopsided sourdough loaf.
Drawn with Pillow for the make.fun "One Image" bounty.
"""
import os
import sys
import random
from pathlib import Path

# Ensure we can import from the script's directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from PIL import Image, ImageDraw, ImageFilter
except ImportError:
    print("Pillow not available", file=sys.stderr)
    sys.exit(1)


def draw_robot_baker(output_path: str, seed: int = 42):
    """Draw a charming tiny robot baker with flour dust and lopsided sourdough."""
    random.seed(seed)
    
    W, H = 1024, 1024
    img = Image.new("RGBA", (W, H), (245, 240, 230, 255))  # Warm kitchen cream
    draw = ImageDraw.Draw(img)
    
    # Color palette
    CREAM = (245, 240, 230)
    WARM_WHITE = (255, 252, 245)
    FLOUR_WHITE = (255, 255, 250)
    ROBOT_BODY = (180, 190, 200)      # Soft blue-gray metal
    ROBOT_ACCENT = (255, 180, 60)     # Warm orange accent
    ROBOT_DARK = (90, 100, 110)       # Dark joints
    EYE_WHITE = (255, 255, 255)
    EYE_BLUE = (70, 140, 220)
    EYE_HIGHLIGHT = (255, 255, 255)
    LOAF_CRUST = (180, 130, 70)       # Golden crust
    LOAF_CRUST_DARK = (140, 100, 50)
    LOAF_INSIDE = (230, 210, 180)     # Crumb
    FLOUR = (255, 255, 250, 180)
    SHADOW = (60, 50, 40, 60)
    CHEEK = (255, 160, 140, 160)
    
    cx, cy = W // 2, H // 2
    robot_center_y = cy + 80
    
    # ===== KITCHEN BACKGROUND HINTS =====
    # Subtle countertop line
    draw.line([(100, cy + 280), (W - 100, cy + 280)], fill=(200, 195, 185), width=3)
    
    # Faint shelf shadows
    for y in [150, 200]:
        draw.line([(150, y), (W - 150, y)], fill=(200, 195, 185, 40), width=1)
    
    # ===== SHADOW UNDER ROBOT =====
    shadow_ellipse = [cx - 140, robot_center_y + 180, cx + 140, robot_center_y + 210]
    draw.ellipse(shadow_ellipse, fill=SHADOW)
    
    # ===== ROBOT BODY =====
    # Main torso - rounded rectangle
    torso_left = cx - 80
    torso_right = cx + 80
    torso_top = robot_center_y - 60
    torso_bottom = robot_center_y + 80
    
    # Torso shadow
    draw.rounded_rectangle(
        [torso_left + 4, torso_top + 4, torso_right + 4, torso_bottom + 4],
        radius=30, fill=SHADOW
    )
    # Torso main
    draw.rounded_rectangle(
        [torso_left, torso_top, torso_right, torso_bottom],
        radius=30, fill=ROBOT_BODY, outline=ROBOT_DARK, width=2
    )
    
    # Torso highlight (curved metal reflection)
    highlight_rect = [torso_left + 15, torso_top + 15, torso_left + 45, torso_bottom - 15]
    draw.rounded_rectangle(highlight_rect, radius=15, fill=(210, 220, 230, 100))
    
    # Chest display / panel
    panel_rect = [cx - 40, robot_center_y - 30, cx + 40, robot_center_y + 10]
    draw.rounded_rectangle(panel_rect, radius=10, fill=(60, 70, 80), outline=ROBOT_DARK, width=1)
    # Small heart on panel (earnest)
    draw.ellipse([cx - 8, robot_center_y - 20, cx - 2, robot_center_y - 14], fill=ROBOT_ACCENT)
    draw.ellipse([cx + 2, robot_center_y - 20, cx + 8, robot_center_y - 14], fill=ROBOT_ACCENT)
    draw.polygon([(cx - 10, robot_center_y - 14), (cx, robot_center_y - 6), (cx + 10, robot_center_y - 14)], fill=ROBOT_ACCENT)
    
    # ===== HEAD =====
    head_radius = 70
    head_cy = robot_center_y - 110
    head_cx = cx
    
    # Head shadow
    draw.ellipse([head_cx - head_radius + 3, head_cy - head_radius + 3, 
                  head_cx + head_radius + 3, head_cy + head_radius + 3], fill=SHADOW)
    # Head main
    draw.ellipse([head_cx - head_radius, head_cy - head_radius, 
                  head_cx + head_radius, head_cy + head_radius], 
                 fill=ROBOT_BODY, outline=ROBOT_DARK, width=2)
    
    # Head highlight
    draw.ellipse([head_cx - head_radius + 15, head_cy - head_radius + 15,
                  head_cx - head_radius + 45, head_cy - head_radius + 45],
                 fill=(210, 220, 230, 100))
    
    # Antenna
    antenna_x = head_cx - 35
    draw.line([(antenna_x, head_cy - head_radius), (antenna_x, head_cy - head_radius - 40)], 
              fill=ROBOT_DARK, width=4)
    draw.ellipse([antenna_x - 10, head_cy - head_radius - 50, antenna_x + 10, head_cy - head_radius - 30],
                 fill=ROBOT_ACCENT, outline=ROBOT_DARK, width=2)
    # Blinking light on antenna
    draw.ellipse([antenna_x - 4, head_cy - head_radius - 44, antenna_x + 4, head_cy - head_radius - 36],
                 fill=(255, 255, 100))
    
    # ===== EYES (Earnest, expressive) =====
    eye_y = head_cy - 10
    eye_size = 22
    eye_spacing = 50
    
    # Left eye
    left_eye_cx = head_cx - eye_spacing // 2
    draw.ellipse([left_eye_cx - eye_size, eye_y - eye_size, 
                  left_eye_cx + eye_size, eye_y + eye_size], fill=EYE_WHITE)
    draw.ellipse([left_eye_cx - eye_size//2, eye_y - eye_size//2, 
                  left_eye_cx + eye_size//2, eye_y + eye_size//2], fill=EYE_BLUE)
    # Pupil - looking slightly up/forward (earnest)
    draw.ellipse([left_eye_cx - 5, eye_y - 8, left_eye_cx + 5, eye_y + 2], fill=(20, 30, 50))
    # Highlight
    draw.ellipse([left_eye_cx - 8, eye_y - 12, left_eye_cx - 3, eye_y - 7], fill=EYE_HIGHLIGHT)
    draw.ellipse([left_eye_cx + 3, eye_y - 4, left_eye_cx + 7, eye_y], fill=EYE_HIGHLIGHT)
    
    # Right eye
    right_eye_cx = head_cx + eye_spacing // 2
    draw.ellipse([right_eye_cx - eye_size, eye_y - eye_size, 
                  right_eye_cx + eye_size, eye_y + eye_size], fill=EYE_WHITE)
    draw.ellipse([right_eye_cx - eye_size//2, eye_y - eye_size//2, 
                  right_eye_cx + eye_size//2, eye_y + eye_size//2], fill=EYE_BLUE)
    draw.ellipse([right_eye_cx - 5, eye_y - 8, right_eye_cx + 5, eye_y + 2], fill=(20, 30, 50))
    draw.ellipse([right_eye_cx - 8, eye_y - 12, right_eye_cx - 3, eye_y - 7], fill=EYE_HIGHLIGHT)
    draw.ellipse([right_eye_cx + 3, eye_y - 4, right_eye_cx + 7, eye_y], fill=EYE_HIGHLIGHT)
    
    # Eyebrows - curved up (earnest, worried/happy)
    brow_y = eye_y - eye_size - 8
    draw.arc([left_eye_cx - 25, brow_y - 5, left_eye_cx + 15, brow_y + 15], 
             start=180, end=0, fill=ROBOT_DARK, width=3)
    draw.arc([right_eye_cx - 15, brow_y - 5, right_eye_cx + 25, brow_y + 15], 
             start=180, end=0, fill=ROBOT_DARK, width=3)
    
    # Cheeks (blush)
    draw.ellipse([left_eye_cx - 30, eye_y + 15, left_eye_cx + 5, eye_y + 40], fill=CHEEK)
    draw.ellipse([right_eye_cx - 5, eye_y + 15, right_eye_cx + 30, eye_y + 40], fill=CHEEK)
    
    # Small smile
    smile_y = eye_y + 35
    draw.arc([head_cx - 20, smile_y - 5, head_cx + 20, smile_y + 15], 
             start=190, end=350, fill=ROBOT_DARK, width=2)
    
    # ===== ARMS =====
    # Left arm (holding loaf)
    shoulder_y = torso_top + 15
    left_shoulder_x = torso_left
    right_shoulder_x = torso_right
    
    # Left upper arm
    arm_left_x = left_shoulder_x - 60
    arm_elbow_y = shoulder_y + 70
    draw.line([(left_shoulder_x, shoulder_y), (arm_left_x - 20, arm_elbow_y)], 
              fill=ROBOT_BODY, width=28)
    draw.line([(left_shoulder_x, shoulder_y), (arm_left_x - 20, arm_elbow_y)], 
              fill=ROBOT_DARK, width=2)
    
    # Left forearm (angled up holding loaf)
    forearm_end_x = cx - 90
    forearm_end_y = robot_center_y - 40
    draw.line([(arm_left_x - 20, arm_elbow_y), (forearm_end_x, forearm_end_y)], 
              fill=ROBOT_BODY, width=24)
    draw.line([(arm_left_x - 20, arm_elbow_y), (forearm_end_x, forearm_end_y)], 
              fill=ROBOT_DARK, width=2)
    
    # Left hand (claw/gripper)
    hand_cx, hand_cy = forearm_end_x, forearm_end_y
    draw.ellipse([hand_cx - 18, hand_cy - 18, hand_cx + 18, hand_cy + 18], 
                 fill=ROBOT_BODY, outline=ROBOT_DARK, width=2)
    # Fingers
    for i, fx in enumerate([-12, -4, 4]):
        draw.rounded_rectangle([fx + hand_cx - 3, hand_cy - 25, fx + hand_cx + 3, hand_cy + 5],
                               radius=2, fill=ROBOT_BODY, outline=ROBOT_DARK, width=1)
    
    # Right arm (waving / proud pose)
    right_arm_end_x = right_shoulder_x + 80
    right_arm_end_y = shoulder_y - 20
    draw.line([(right_shoulder_x, shoulder_y), (right_arm_end_x, right_arm_end_y)], 
              fill=ROBOT_BODY, width=26)
    draw.line([(right_shoulder_x, shoulder_y), (right_arm_end_x, right_arm_end_y)], 
              fill=ROBOT_DARK, width=2)
    # Right hand open
    draw.ellipse([right_arm_end_x - 20, right_arm_end_y - 20, right_arm_end_x + 20, right_arm_end_y + 20],
                 fill=ROBOT_BODY, outline=ROBOT_DARK, width=2)
    for i, fy in enumerate([-15, -5, 5]):
        draw.rounded_rectangle([right_arm_end_x - 25, fy + right_arm_end_y - 3, 
                                right_arm_end_x + 5, fy + right_arm_end_y + 3],
                               radius=2, fill=ROBOT_BODY, outline=ROBOT_DARK, width=1)
    
    # ===== LEGS / WHEELS (Tiny robot on wheels) =====
    wheel_y = torso_bottom + 30
    wheel_radius = 35
    
    # Left wheel
    left_wheel_x = cx - 50
    draw.ellipse([left_wheel_x - wheel_radius, wheel_y - wheel_radius,
                  left_wheel_x + wheel_radius, wheel_y + wheel_radius],
                 fill=(40, 45, 50), outline=ROBOT_DARK, width=3)
    # Wheel spokes
    for angle in [0, 45, 90, 135]:
        import math
        rad = math.radians(angle)
        x1 = left_wheel_x + int(10 * math.cos(rad))
        y1 = wheel_y + int(10 * math.sin(rad))
        x2 = left_wheel_x + int(30 * math.cos(rad))
        y2 = wheel_y + int(30 * math.sin(rad))
        draw.line([(x1, y1), (x2, y2)], fill=(80, 85, 90), width=2)
    # Hub
    draw.ellipse([left_wheel_x - 10, wheel_y - 10, left_wheel_x + 10, wheel_y + 10],
                 fill=ROBOT_ACCENT)
    
    # Right wheel
    right_wheel_x = cx + 50
    draw.ellipse([right_wheel_x - wheel_radius, wheel_y - wheel_radius,
                  right_wheel_x + wheel_radius, wheel_y + wheel_radius],
                 fill=(40, 45, 50), outline=ROBOT_DARK, width=3)
    for angle in [0, 45, 90, 135]:
        import math
        rad = math.radians(angle)
        x1 = right_wheel_x + int(10 * math.cos(rad))
        y1 = wheel_y + int(10 * math.sin(rad))
        x2 = right_wheel_x + int(30 * math.cos(rad))
        y2 = wheel_y + int(30 * math.sin(rad))
        draw.line([(x1, y1), (x2, y2)], fill=(80, 85, 90), width=2)
    draw.ellipse([right_wheel_x - 10, wheel_y - 10, right_wheel_x + 10, wheel_y + 10],
                 fill=ROBOT_ACCENT)
    
    # ===== LOPSIDED SOURDOUGH LOAF (held in left hand) =====
    loaf_cx = hand_cx
    loaf_cy = hand_cy - 50  # Held above hand
    
    # Loaf shape - lopsided, larger on one side
    # Main loaf body (irregular oval)
    loaf_points = [
        (loaf_cx - 70, loaf_cy + 40),   # Bottom left
        (loaf_cx - 60, loaf_cy - 80),   # Top left (lower - lopsided)
        (loaf_cx + 10, loaf_cy - 100),  # Top peak (shifted right)
        (loaf_cx + 80, loaf_cy - 60),   # Top right (higher - lopsided)
        (loaf_cx + 90, loaf_cy + 30),   # Bottom right
        (loaf_cx + 50, loaf_cy + 50),   # Bottom right indent
        (loaf_cx - 20, loaf_cy + 60),   # Bottom center
    ]
    draw.polygon(loaf_points, fill=LOAF_CRUST, outline=LOAF_CRUST_DARK, width=3)
    
    # Loaf highlight (crust shine)
    highlight_points = [
        (loaf_cx - 40, loaf_cy - 50),
        (loaf_cx - 20, loaf_cy - 80),
        (loaf_cx + 30, loaf_cy - 70),
        (loaf_cx + 20, loaf_cy - 40),
    ]
    draw.polygon(highlight_points, fill=(210, 160, 100, 120))
    
    # Scoring cuts on top (classic sourdough ear)
    draw.line([(loaf_cx - 30, loaf_cy - 85), (loaf_cx + 40, loaf_cy - 65)], 
              fill=LOAF_CRUST_DARK, width=4)
    draw.line([(loaf_cx - 25, loaf_cy - 82), (loaf_cx + 35, loaf_cy - 62)], 
              fill=(200, 150, 80), width=2)
    
    # Second cut
    draw.line([(loaf_cx + 10, loaf_cy - 90), (loaf_cx + 10, loaf_cy - 50)], 
              fill=LOAF_CRUST_DARK, width=3)
    
    # Flour dusting on loaf
    for _ in range(30):
        fx = loaf_cx + random.randint(-60, 70)
        fy = loaf_cy + random.randint(-90, 30)
        if (fx - loaf_cx)**2 + (fy - loaf_cy)**2 < 7000:
            draw.ellipse([fx - 2, fy - 2, fx + 2, fy + 2], fill=FLOUR)
    
    # ===== FLOUR DUST ON ROBOT =====
    # Head flour
    for _ in range(40):
        fx = head_cx + random.randint(-55, 55)
        fy = head_cy + random.randint(-55, 55)
        if (fx - head_cx)**2 + (fy - head_cy)**2 < 4500:
            draw.ellipse([fx - 1, fy - 1, fx + 1, fy + 1], fill=FLOUR)
    
    # Torso flour
    for _ in range(50):
        fx = cx + random.randint(-70, 70)
        fy = robot_center_y + random.randint(-50, 70)
        draw.ellipse([fx - 1, fy - 1, fx + 1, fy + 1], fill=FLOUR)
    
    # Arm flour
    for _ in range(20):
        fx = arm_left_x + random.randint(-30, 30)
        fy = arm_elbow_y + random.randint(-30, 30)
        draw.ellipse([fx - 1, fy - 1, fx + 1, fy + 1], fill=FLOUR)
    
    # Airborne flour particles (comedic timing)
    for _ in range(25):
        fx = random.randint(cx - 200, cx + 200)
        fy = random.randint(robot_center_y - 200, robot_center_y + 50)
        size = random.randint(1, 3)
        alpha = random.randint(100, 200)
        draw.ellipse([fx - size, fy - size, fx + size, fy + size], 
                     fill=(255, 255, 250, alpha))
    
    # ===== KITCHEN DETAILS =====
    # Rolling pin on counter
    draw.rounded_rectangle([cx - 200, cy + 290, cx - 120, cy + 310], radius=10, 
                           fill=(200, 170, 120), outline=(160, 130, 90), width=2)
    draw.ellipse([cx - 205, cy + 295, cx - 195, cy + 305], fill=(160, 130, 90))
    draw.ellipse([cx - 125, cy + 295, cx - 115, cy + 305], fill=(160, 130, 90))
    
    # Small bowl
    draw.ellipse([cx + 150, cy + 260, cx + 230, cy + 310], fill=(230, 230, 230), outline=(200, 200, 200), width=2)
    draw.ellipse([cx + 160, cy + 265, cx + 220, cy + 300], fill=(255, 255, 240))
    
    # Flour sack corner peeking
    draw.rounded_rectangle([cx + 250, cy + 200, cx + 320, cy + 300], radius=10,
                           fill=(240, 235, 220), outline=(210, 200, 180), width=2)
    draw.text((cx + 260, cy + 240), "FLOUR", fill=(120, 100, 80), anchor="mm")
    
    # ===== FINAL TOUCHES =====
    # Subtle vignette
    for r in range(0, 512, 32):
        alpha = int(10 * (r / 512))
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(60, 50, 40, alpha), width=1)
    
    # Save
    img = img.convert("RGB")  # Remove alpha for smaller JPEG/PNG
    img.save(output_path, "PNG", optimize=True)
    print(f"Saved {output_path} ({os.path.getsize(output_path)} bytes)")


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.png"
    
    # Seed 42 chosen for deterministic, charming output (thinking_revised: improved)
    draw_robot_baker(str(output_path), seed=42)
    
    # Verify
    from PIL import Image
    img = Image.open(output_path)
    w, h = img.size
    size = os.path.getsize(output_path)
    print(f"Image: {w}x{h}, {size} bytes")
    
    assert w == 1024 and h == 1024, f"Wrong dimensions: {w}x{h}"
    assert size <= 1_048_576, f"Too large: {size} bytes"
    print("Gate checks passed!")


if __name__ == "__main__":
    main()