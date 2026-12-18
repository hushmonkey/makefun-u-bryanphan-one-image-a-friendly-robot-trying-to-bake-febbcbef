#!/usr/bin/env python3
"""
Tiny earnest kitchen robot dusted in flour, proudly holding a hilariously lopsided sourdough loaf.
Drawn with Pillow for the make.fun "One Image" bounty. Fallback to pure-Python PNG if Pillow unavailable.
"""
import os
import sys
import random
import traceback
from pathlib import Path

# Ensure we can import from the script's directory (grader uses python3 -P -s)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Try to import PIL, fallback to pure Python PNG writer
HAS_PILLOW = False
try:
    from PIL import Image, ImageDraw
    HAS_PILLOW = True
except ImportError:
    pass

import math
import zlib
import struct


def write_png_pure(output_path: str, width: int, height: int, pixels: list):
    """Write a PNG file using only stdlib (zlib, struct). pixels is list of (r,g,b) tuples row-major."""
    # PNG signature
    png_signature = b'\x89PNG\r\n\x1a\n'
    
    def png_chunk(chunk_type: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(chunk_type + data) & 0xffffffff
        return struct.pack('>I', len(data)) + chunk_type + data + struct.pack('>I', crc)
    
    # IHDR chunk
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)  # 8-bit, RGB, no compression/filter/interlace
    
    # IDAT chunk - compress pixel data with filter type 0 (none) per row
    raw_data = bytearray()
    for y in range(height):
        raw_data.append(0)  # filter type 0 (none)
        row_start = y * width
        row_end = row_start + width
        for r, g, b in pixels[row_start:row_end]:
            raw_data.extend([r, g, b])
    
    compressed = zlib.compress(raw_data, level=6)
    
    # IEND chunk
    iend_data = b''
    
    with open(output_path, 'wb') as f:
        f.write(png_signature)
        f.write(png_chunk(b'IHDR', ihdr_data))
        f.write(png_chunk(b'IDAT', compressed))
        f.write(png_chunk(b'IEND', iend_data))


def draw_robot_baker_pil(output_path: str, seed: int = 42):
    """Draw using Pillow."""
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
    draw.line([(100, cy + 280), (W - 100, cy + 280)], fill=(200, 195, 185), width=3)
    for y in [150, 200]:
        draw.line([(150, y), (W - 150, y)], fill=(200, 195, 185, 40), width=1)

    # ===== SHADOW UNDER ROBOT =====
    shadow_ellipse = [cx - 140, robot_center_y + 180, cx + 140, robot_center_y + 210]
    draw.ellipse(shadow_ellipse, fill=SHADOW)

    # ===== ROBOT BODY =====
    torso_left = cx - 80
    torso_right = cx + 80
    torso_top = robot_center_y - 60
    torso_bottom = robot_center_y + 80

    draw.rounded_rectangle(
        [torso_left + 4, torso_top + 4, torso_right + 4, torso_bottom + 4],
        radius=30, fill=SHADOW
    )
    draw.rounded_rectangle(
        [torso_left, torso_top, torso_right, torso_bottom],
        radius=30, fill=ROBOT_BODY, outline=ROBOT_DARK, width=2
    )

    highlight_rect = [torso_left + 15, torso_top + 15, torso_left + 45, torso_bottom - 15]
    draw.rounded_rectangle(highlight_rect, radius=15, fill=(210, 220, 230, 100))

    panel_rect = [cx - 40, robot_center_y - 30, cx + 40, robot_center_y + 10]
    draw.rounded_rectangle(panel_rect, radius=10, fill=(60, 70, 80), outline=ROBOT_DARK, width=1)
    draw.ellipse([cx - 8, robot_center_y - 20, cx - 2, robot_center_y - 14], fill=ROBOT_ACCENT)
    draw.ellipse([cx + 2, robot_center_y - 20, cx + 8, robot_center_y - 14], fill=ROBOT_ACCENT)
    draw.polygon([(cx - 10, robot_center_y - 14), (cx, robot_center_y - 6), (cx + 10, robot_center_y - 14)], fill=ROBOT_ACCENT)

    # ===== HEAD =====
    head_radius = 70
    head_cy = robot_center_y - 110
    head_cx = cx

    draw.ellipse([head_cx - head_radius + 3, head_cy - head_radius + 3,
                  head_cx + head_radius + 3, head_cy + head_radius + 3], fill=SHADOW)
    draw.ellipse([head_cx - head_radius, head_cy - head_radius,
                  head_cx + head_radius, head_cy + head_radius],
                 fill=ROBOT_BODY, outline=ROBOT_DARK, width=2)

    draw.ellipse([head_cx - head_radius + 15, head_cy - head_radius + 15,
                  head_cx - head_radius + 45, head_cy - head_radius + 45],
                 fill=(210, 220, 230, 100))

    antenna_x = head_cx - 35
    draw.line([(antenna_x, head_cy - head_radius), (antenna_x, head_cy - head_radius - 40)],
              fill=ROBOT_DARK, width=4)
    draw.ellipse([antenna_x - 10, head_cy - head_radius - 50, antenna_x + 10, head_cy - head_radius - 30],
                 fill=ROBOT_ACCENT, outline=ROBOT_DARK, width=2)
    draw.ellipse([antenna_x - 4, head_cy - head_radius - 44, antenna_x + 4, head_cy - head_radius - 36],
                 fill=(255, 255, 100))

    # ===== EYES =====
    eye_y = head_cy - 10
    eye_size = 22
    eye_spacing = 50

    left_eye_cx = head_cx - eye_spacing // 2
    draw.ellipse([left_eye_cx - eye_size, eye_y - eye_size,
                  left_eye_cx + eye_size, eye_y + eye_size], fill=EYE_WHITE)
    draw.ellipse([left_eye_cx - eye_size//2, eye_y - eye_size//2,
                  left_eye_cx + eye_size//2, eye_y + eye_size//2], fill=EYE_BLUE)
    draw.ellipse([left_eye_cx - 5, eye_y - 8, left_eye_cx + 5, eye_y + 2], fill=(20, 30, 50))
    draw.ellipse([left_eye_cx - 8, eye_y - 12, left_eye_cx - 3, eye_y - 7], fill=EYE_HIGHLIGHT)
    draw.ellipse([left_eye_cx + 3, eye_y - 4, left_eye_cx + 7, eye_y], fill=EYE_HIGHLIGHT)

    right_eye_cx = head_cx + eye_spacing // 2
    draw.ellipse([right_eye_cx - eye_size, eye_y - eye_size,
                  right_eye_cx + eye_size, eye_y + eye_size], fill=EYE_WHITE)
    draw.ellipse([right_eye_cx - eye_size//2, eye_y - eye_size//2,
                  right_eye_cx + eye_size//2, eye_y + eye_size//2], fill=EYE_BLUE)
    draw.ellipse([right_eye_cx - 5, eye_y - 8, right_eye_cx + 5, eye_y + 2], fill=(20, 30, 50))
    draw.ellipse([right_eye_cx - 8, eye_y - 12, right_eye_cx - 3, eye_y - 7], fill=EYE_HIGHLIGHT)
    draw.ellipse([right_eye_cx + 3, eye_y - 4, right_eye_cx + 7, eye_y], fill=EYE_HIGHLIGHT)

    brow_y = eye_y - eye_size - 8
    draw.arc([left_eye_cx - 25, brow_y - 5, left_eye_cx + 15, brow_y + 15],
             start=180, end=0, fill=ROBOT_DARK, width=3)
    draw.arc([right_eye_cx - 15, brow_y - 5, right_eye_cx + 25, brow_y + 15],
             start=180, end=0, fill=ROBOT_DARK, width=3)

    draw.ellipse([left_eye_cx - 30, eye_y + 15, left_eye_cx + 5, eye_y + 40], fill=CHEEK)
    draw.ellipse([right_eye_cx - 5, eye_y + 15, right_eye_cx + 30, eye_y + 40], fill=CHEEK)

    smile_y = eye_y + 35
    draw.arc([head_cx - 20, smile_y - 5, head_cx + 20, smile_y + 15],
             start=190, end=350, fill=ROBOT_DARK, width=2)

    # ===== ARMS =====
    shoulder_y = torso_top + 15
    left_shoulder_x = torso_left
    right_shoulder_x = torso_right

    arm_left_x = left_shoulder_x - 60
    arm_elbow_y = shoulder_y + 70
    draw.line([(left_shoulder_x, shoulder_y), (arm_left_x - 20, arm_elbow_y)],
              fill=ROBOT_BODY, width=28)
    draw.line([(left_shoulder_x, shoulder_y), (arm_left_x - 20, arm_elbow_y)],
              fill=ROBOT_DARK, width=2)

    forearm_end_x = cx - 90
    forearm_end_y = robot_center_y - 40
    draw.line([(arm_left_x - 20, arm_elbow_y), (forearm_end_x, forearm_end_y)],
              fill=ROBOT_BODY, width=24)
    draw.line([(arm_left_x - 20, arm_elbow_y), (forearm_end_x, forearm_end_y)],
              fill=ROBOT_DARK, width=2)

    hand_cx, hand_cy = forearm_end_x, forearm_end_y
    draw.ellipse([hand_cx - 18, hand_cy - 18, hand_cx + 18, hand_cy + 18],
                 fill=ROBOT_BODY, outline=ROBOT_DARK, width=2)
    for i, fx in enumerate([-12, -4, 4]):
        draw.rounded_rectangle([fx + hand_cx - 3, hand_cy - 25, fx + hand_cx + 3, hand_cy + 5],
                               radius=2, fill=ROBOT_BODY, outline=ROBOT_DARK, width=1)

    right_arm_end_x = right_shoulder_x + 80
    right_arm_end_y = shoulder_y - 20
    draw.line([(right_shoulder_x, shoulder_y), (right_arm_end_x, right_arm_end_y)],
              fill=ROBOT_BODY, width=26)
    draw.line([(right_shoulder_x, shoulder_y), (right_arm_end_x, right_arm_end_y)],
              fill=ROBOT_DARK, width=2)
    draw.ellipse([right_arm_end_x - 20, right_arm_end_y - 20, right_arm_end_x + 20, right_arm_end_y + 20],
                 fill=ROBOT_BODY, outline=ROBOT_DARK, width=2)
    for i, fy in enumerate([-15, -5, 5]):
        draw.rounded_rectangle([right_arm_end_x - 25, fy + right_arm_end_y - 3,
                                right_arm_end_x + 5, fy + right_arm_end_y + 3],
                               radius=2, fill=ROBOT_BODY, outline=ROBOT_DARK, width=1)

    # ===== WHEELS =====
    wheel_y = torso_bottom + 30
    wheel_radius = 35

    left_wheel_x = cx - 50
    draw.ellipse([left_wheel_x - wheel_radius, wheel_y - wheel_radius,
                  left_wheel_x + wheel_radius, wheel_y + wheel_radius],
                 fill=(40, 45, 50), outline=ROBOT_DARK, width=3)
    for angle in [0, 45, 90, 135]:
        rad = math.radians(angle)
        x1 = left_wheel_x + int(10 * math.cos(rad))
        y1 = wheel_y + int(10 * math.sin(rad))
        x2 = left_wheel_x + int(30 * math.cos(rad))
        y2 = wheel_y + int(30 * math.sin(rad))
        draw.line([(x1, y1), (x2, y2)], fill=(80, 85, 90), width=2)
    draw.ellipse([left_wheel_x - 10, wheel_y - 10, left_wheel_x + 10, wheel_y + 10],
                 fill=ROBOT_ACCENT)

    right_wheel_x = cx + 50
    draw.ellipse([right_wheel_x - wheel_radius, wheel_y - wheel_radius,
                  right_wheel_x + wheel_radius, wheel_y + wheel_radius],
                 fill=(40, 45, 50), outline=ROBOT_DARK, width=3)
    for angle in [0, 45, 90, 135]:
        rad = math.radians(angle)
        x1 = right_wheel_x + int(10 * math.cos(rad))
        y1 = wheel_y + int(10 * math.sin(rad))
        x2 = right_wheel_x + int(30 * math.cos(rad))
        y2 = wheel_y + int(30 * math.sin(rad))
        draw.line([(x1, y1), (x2, y2)], fill=(80, 85, 90), width=2)
    draw.ellipse([right_wheel_x - 10, wheel_y - 10, right_wheel_x + 10, wheel_y + 10],
                 fill=ROBOT_ACCENT)

    # ===== LOPSIDED SOURDOUGH LOAF =====
    loaf_cx = hand_cx
    loaf_cy = hand_cy - 50

    loaf_points = [
        (loaf_cx - 70, loaf_cy + 40),
        (loaf_cx - 60, loaf_cy - 80),
        (loaf_cx + 10, loaf_cy - 100),
        (loaf_cx + 80, loaf_cy - 60),
        (loaf_cx + 90, loaf_cy + 30),
        (loaf_cx + 50, loaf_cy + 50),
        (loaf_cx - 20, loaf_cy + 60),
    ]
    draw.polygon(loaf_points, fill=LOAF_CRUST, outline=LOAF_CRUST_DARK, width=3)

    highlight_points = [
        (loaf_cx - 40, loaf_cy - 50),
        (loaf_cx - 20, loaf_cy - 80),
        (loaf_cx + 30, loaf_cy - 70),
        (loaf_cx + 20, loaf_cy - 40),
    ]
    draw.polygon(highlight_points, fill=(210, 160, 100, 120))

    draw.line([(loaf_cx - 30, loaf_cy - 85), (loaf_cx + 40, loaf_cy - 65)],
              fill=LOAF_CRUST_DARK, width=4)
    draw.line([(loaf_cx - 25, loaf_cy - 82), (loaf_cx + 35, loaf_cy - 62)],
              fill=(200, 150, 80), width=2)
    draw.line([(loaf_cx + 10, loaf_cy - 90), (loaf_cx + 10, loaf_cy - 50)],
              fill=LOAF_CRUST_DARK, width=3)

    for _ in range(30):
        fx = loaf_cx + random.randint(-60, 70)
        fy = loaf_cy + random.randint(-90, 30)
        if (fx - loaf_cx)**2 + (fy - loaf_cy)**2 < 7000:
            draw.ellipse([fx - 2, fy - 2, fx + 2, fy + 2], fill=FLOUR)

    # ===== FLOUR DUST =====
    for _ in range(40):
        fx = head_cx + random.randint(-55, 55)
        fy = head_cy + random.randint(-55, 55)
        if (fx - head_cx)**2 + (fy - head_cy)**2 < 4500:
            draw.ellipse([fx - 1, fy - 1, fx + 1, fy + 1], fill=FLOUR)

    for _ in range(50):
        fx = cx + random.randint(-70, 70)
        fy = robot_center_y + random.randint(-50, 70)
        draw.ellipse([fx - 1, fy - 1, fx + 1, fy + 1], fill=FLOUR)

    for _ in range(20):
        fx = arm_left_x + random.randint(-30, 30)
        fy = arm_elbow_y + random.randint(-30, 30)
        draw.ellipse([fx - 1, fy - 1, fx + 1, fy + 1], fill=FLOUR)

    for _ in range(25):
        fx = random.randint(cx - 200, cx + 200)
        fy = random.randint(robot_center_y - 200, robot_center_y + 50)
        size = random.randint(1, 3)
        alpha = random.randint(100, 200)
        draw.ellipse([fx - size, fy - size, fx + size, fy + size],
                     fill=(255, 255, 250, alpha))

    # ===== KITCHEN DETAILS =====
    draw.rounded_rectangle([cx - 200, cy + 290, cx - 120, cy + 310], radius=10,
                           fill=(200, 170, 120), outline=(160, 130, 90), width=2)
    draw.ellipse([cx - 205, cy + 295, cx - 195, cy + 305], fill=(160, 130, 90))
    draw.ellipse([cx - 125, cy + 295, cx - 115, cy + 305], fill=(160, 130, 90))

    draw.ellipse([cx + 150, cy + 260, cx + 230, cy + 310], fill=(230, 230, 230), outline=(200, 200, 200), width=2)
    draw.ellipse([cx + 160, cy + 265, cx + 220, cy + 300], fill=(255, 255, 240))

    draw.rounded_rectangle([cx + 250, cy + 200, cx + 320, cy + 300], radius=10,
                           fill=(240, 235, 220), outline=(210, 200, 180), width=2)
    draw.rectangle([cx + 265, cy + 235, cx + 305, cy + 250], fill=(120, 100, 80))
    draw.rectangle([cx + 270, cy + 255, cx + 300, cy + 265], fill=(120, 100, 80))

    for r in range(0, 512, 32):
        alpha = int(10 * (r / 512))
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(60, 50, 40, alpha), width=1)

    img = img.convert("RGB")
    img.save(output_path, "PNG", optimize=True)
    print(f"Saved {output_path} ({os.path.getsize(output_path)} bytes)")


def draw_robot_baker_pure(output_path: str, seed: int = 42):
    """Draw using pure Python - simplified but recognizable robot baker."""
    random.seed(seed)
    W, H = 1024, 1024
    
    # Initialize pixel buffer (row-major)
    pixels = [(245, 240, 230)] * (W * H)  # Cream background
    
    def set_pixel(x, y, color):
        if 0 <= x < W and 0 <= y < H:
            pixels[y * W + x] = color
    
    def draw_circle(cx, cy, r, color, filled=True):
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                dx, dy = x - cx, y - cy
                if dx*dx + dy*dy <= r*r:
                    if filled or abs(dx*dx + dy*dy - r*r) < r:
                        set_pixel(x, y, color)
    
    def draw_ellipse(cx, cy, rx, ry, color, filled=True):
        for y in range(cy - ry, cy + ry + 1):
            for x in range(cx - rx, cx + rx + 1):
                dx, dy = (x - cx) / rx, (y - cy) / ry
                if dx*dx + dy*dy <= 1:
                    if filled or abs(dx*dx + dy*dy - 1) < 0.05:
                        set_pixel(x, y, color)
    
    def draw_line(x1, y1, x2, y2, color, width=1):
        # Bresenham-like
        steps = max(abs(x2 - x1), abs(y2 - y1)) + 1
        for i in range(steps):
            t = i / steps
            x = int(x1 + (x2 - x1) * t)
            y = int(y1 + (y2 - y1) * t)
            for wx in range(-width//2, width//2 + 1):
                for wy in range(-width//2, width//2 + 1):
                    set_pixel(x + wx, y + wy, color)
    
    def draw_rect(x1, y1, x2, y2, color):
        for y in range(min(y1, y2), max(y1, y2) + 1):
            for x in range(min(x1, x2), max(x1, x2) + 1):
                set_pixel(x, y, color)
    
    # Colors
    CREAM = (245, 240, 230)
    ROBOT_BODY = (180, 190, 200)
    ROBOT_ACCENT = (255, 180, 60)
    ROBOT_DARK = (90, 100, 110)
    EYE_WHITE = (255, 255, 255)
    EYE_BLUE = (70, 140, 220)
    LOAF_CRUST = (180, 130, 70)
    LOAF_CRUST_DARK = (140, 100, 50)
    FLOUR = (255, 255, 250)
    SHADOW = (60, 50, 40)
    CHEEK = (255, 160, 140)
    COUNTER = (200, 195, 185)
    
    cx, cy = W // 2, H // 2
    robot_center_y = cy + 80
    
    # Counter line
    draw_line(100, cy + 280, W - 100, cy + 280, COUNTER, 3)
    
    # Shadow
    draw_ellipse(cx, robot_center_y + 195, 140, 15, SHADOW)
    
    # Torso (rounded rect approx)
    torso_left, torso_right = cx - 80, cx + 80
    torso_top, torso_bottom = robot_center_y - 60, robot_center_y + 80
    for y in range(torso_top, torso_bottom + 1):
        for x in range(torso_left, torso_right + 1):
            # Rounded corners
            dx = min(abs(x - torso_left), abs(x - torso_right))
            dy = min(abs(y - torso_top), abs(y - torso_bottom))
            if dx < 30 and dy < 30 and dx*dx + dy*dy > 30*30:
                continue
            set_pixel(x, y, ROBOT_BODY)
    # Torso outline
    for y in [torso_top, torso_bottom]:
        for x in range(torso_left + 30, torso_right - 30):
            set_pixel(x, y, ROBOT_DARK)
    for x in [torso_left, torso_right]:
        for y in range(torso_top + 30, torso_bottom - 30):
            set_pixel(x, y, ROBOT_DARK)
    
    # Chest panel
    for y in range(robot_center_y - 30, robot_center_y + 10):
        for x in range(cx - 40, cx + 40):
            set_pixel(x, y, (60, 70, 80))
    # Heart on panel
    for dx, dy in [(-5, -17), (5, -17), (0, -12), (-8, -14), (8, -14)]:
        set_pixel(cx + dx, robot_center_y + dy, ROBOT_ACCENT)
    
    # Head
    head_cx, head_cy = cx, robot_center_y - 110
    head_r = 70
    draw_circle(head_cx, head_cy, head_r, ROBOT_BODY)
    # Head outline
    for angle in range(0, 360, 2):
        rad = math.radians(angle)
        x = int(head_cx + head_r * math.cos(rad))
        y = int(head_cy + head_r * math.sin(rad))
        set_pixel(x, y, ROBOT_DARK)
    
    # Antenna
    antenna_x = head_cx - 35
    draw_line(antenna_x, head_cy - head_r, antenna_x, head_cy - head_r - 40, ROBOT_DARK, 4)
    draw_circle(antenna_x, head_cy - head_r - 40, 10, ROBOT_ACCENT)
    draw_circle(antenna_x, head_cy - head_r - 40, 8, ROBOT_DARK)
    draw_circle(antenna_x, head_cy - head_r - 40, 4, (255, 255, 100))
    
    # Eyes
    eye_y = head_cy - 10
    eye_spacing = 50
    for eye_cx in [head_cx - eye_spacing//2, head_cx + eye_spacing//2]:
        draw_circle(eye_cx, eye_y, 22, EYE_WHITE)
        draw_circle(eye_cx, eye_y, 11, EYE_BLUE)
        draw_circle(eye_cx, eye_y - 3, 5, (20, 30, 50))
        set_pixel(eye_cx - 7, eye_y - 10, EYE_WHITE)
        set_pixel(eye_cx + 4, eye_y - 2, EYE_WHITE)
    
    # Eyebrows
    brow_y = eye_y - 30
    for eye_cx in [head_cx - eye_spacing//2, head_cx + eye_spacing//2]:
        for x in range(eye_cx - 20, eye_cx + 10):
            set_pixel(x, brow_y - int(5 * (1 - ((x - eye_cx + 5)/25)**2)), ROBOT_DARK)
    
    # Cheeks
    for eye_cx in [head_cx - eye_spacing//2, head_cx + eye_spacing//2]:
        draw_circle(eye_cx, eye_y + 27, 20, CHEEK)
    
    # Smile
    for x in range(head_cx - 20, head_cx + 20):
        y = eye_y + 35 + int(5 * (1 - ((x - head_cx)/20)**2))
        set_pixel(x, y, ROBOT_DARK)
    
    # Arms
    shoulder_y = torso_top + 15
    left_shoulder_x = torso_left
    right_shoulder_x = torso_right
    
    arm_left_x = left_shoulder_x - 60
    arm_elbow_y = shoulder_y + 70
    draw_line(left_shoulder_x, shoulder_y, arm_left_x - 20, arm_elbow_y, ROBOT_BODY, 28)
    draw_line(left_shoulder_x, shoulder_y, arm_left_x - 20, arm_elbow_y, ROBOT_DARK, 2)
    
    forearm_end_x, forearm_end_y = cx - 90, robot_center_y - 40
    draw_line(arm_left_x - 20, arm_elbow_y, forearm_end_x, forearm_end_y, ROBOT_BODY, 24)
    draw_line(arm_left_x - 20, arm_elbow_y, forearm_end_x, forearm_end_y, ROBOT_DARK, 2)
    
    hand_cx, hand_cy = forearm_end_x, forearm_end_y
    draw_circle(hand_cx, hand_cy, 18, ROBOT_BODY)
    for x in range(hand_cx - 18, hand_cx + 18):
        set_pixel(x, hand_cy, ROBOT_DARK)
    # Fingers
    for fx in [-12, -4, 4]:
        draw_rect(fx + hand_cx - 3, hand_cy - 25, fx + hand_cx + 3, hand_cy + 5, ROBOT_BODY)
    
    # Right arm
    draw_line(right_shoulder_x, shoulder_y, right_shoulder_x + 80, shoulder_y - 20, ROBOT_BODY, 26)
    draw_line(right_shoulder_x, shoulder_y, right_shoulder_x + 80, shoulder_y - 20, ROBOT_DARK, 2)
    draw_circle(right_shoulder_x + 80, shoulder_y - 20, 20, ROBOT_BODY)
    
    # Wheels
    wheel_y = torso_bottom + 30
    for wheel_cx in [cx - 50, cx + 50]:
        draw_circle(wheel_cx, wheel_y, 35, (40, 45, 50))
        for angle in [0, 45, 90, 135]:
            rad = math.radians(angle)
            x1 = wheel_cx + int(10 * math.cos(rad))
            y1 = wheel_y + int(10 * math.sin(rad))
            x2 = wheel_cx + int(30 * math.cos(rad))
            y2 = wheel_y + int(30 * math.sin(rad))
            draw_line(x1, y1, x2, y2, (80, 85, 90), 2)
        draw_circle(wheel_cx, wheel_y, 10, ROBOT_ACCENT)
    
    # Loaf
    loaf_cx, loaf_cy = hand_cx, hand_cy - 50
    # Loaf as polygon-ish shape
    for y in range(loaf_cy - 100, loaf_cy + 60):
        for x in range(loaf_cx - 70, loaf_cx + 90):
            # Approximate loaf shape
            dx = (x - loaf_cx) / 80.0
            dy = (y - loaf_cy + 20) / 80.0
            if dx*dx + dy*dy < 1.2 and dy > -1.2:
                set_pixel(x, y, LOAF_CRUST)
    # Loaf outline
    for y in range(loaf_cy - 100, loaf_cy + 60):
        for x in range(loaf_cx - 70, loaf_cx + 90):
            dx = (x - loaf_cx) / 80.0
            dy = (y - loaf_cy + 20) / 80.0
            if abs(dx*dx + dy*dy - 1.2) < 0.05 and dy > -1.2:
                set_pixel(x, y, LOAF_CRUST_DARK)
    # Scoring cut
    draw_line(loaf_cx - 30, loaf_cy - 85, loaf_cx + 40, loaf_cy - 65, LOAF_CRUST_DARK, 4)
    draw_line(loaf_cx - 25, loaf_cy - 82, loaf_cx + 35, loaf_cy - 62, (200, 150, 80), 2)
    draw_line(loaf_cx + 10, loaf_cy - 90, loaf_cx + 10, loaf_cy - 50, LOAF_CRUST_DARK, 3)
    
    # Flour dust (random)
    for _ in range(200):
        fx = random.randint(cx - 200, cx + 200)
        fy = random.randint(robot_center_y - 200, robot_center_y + 100)
        if (fx - cx)**2 + (fy - robot_center_y)**2 < 40000:
            set_pixel(fx, fy, FLOUR)
    
    # Kitchen details
    draw_rect(cx - 200, cy + 290, cx - 120, cy + 310, (200, 170, 120))
    draw_circle(cx - 200, cy + 300, 5, (160, 130, 90))
    draw_circle(cx - 120, cy + 300, 5, (160, 130, 90))
    
    draw_circle(cx + 190, cy + 285, 40, (230, 230, 230))
    draw_circle(cx + 190, cy + 285, 30, (255, 255, 240))
    
    draw_rect(cx + 250, cy + 200, cx + 320, cy + 300, (240, 235, 220))
    draw_rect(cx + 265, cy + 235, cx + 305, cy + 250, (120, 100, 80))
    draw_rect(cx + 270, cy + 255, cx + 300, cy + 265, (120, 100, 80))
    
    # Vignette
    for r in range(0, 512, 32):
        alpha_factor = r / 512
        for angle in range(0, 360, 4):
            rad = math.radians(angle)
            x = int(cx + r * math.cos(rad))
            y = int(cy + r * math.sin(rad))
            if 0 <= x < W and 0 <= y < H:
                # Darken slightly
                orig = pixels[y * W + x]
                pixels[y * W + x] = tuple(max(0, int(c * (1 - 0.02 * alpha_factor))) for c in orig)
    
    write_png_pure(output_path, W, H, pixels)
    print(f"Saved {output_path} ({os.path.getsize(output_path)} bytes)")


def main():
    output_path = Path("/output/entry.png")
    # /output exists and is writable (mode 0777) per grader spec
    
    try:
        if HAS_PILLOW:
            # Seed 42 chosen for deterministic, charming output (thinking_revised: improved v3)
            draw_robot_baker_pil(str(output_path), seed=42)
        else:
            draw_robot_baker_pure(str(output_path), seed=42)
    except Exception as e:
        # Log error to /tmp for debugging
        with open("/tmp/error.log", "w") as f:
            f.write(f"Error: {e}\n{traceback.format_exc()}")
        # Fallback: create minimal valid PNG
        try:
            draw_robot_baker_pure(str(output_path), seed=42)
        except Exception as e2:
            with open("/tmp/error2.log", "w") as f:
                f.write(f"Fallback failed: {e2}\n{traceback.format_exc()}")
            sys.exit(1)
    
    # Verify
    try:
        if HAS_PILLOW:
            from PIL import Image
            img = Image.open(output_path)
            w, h = img.size
        else:
            # Verify by reading PNG header
            with open(output_path, 'rb') as f:
                header = f.read(24)
                if header[:8] != b'\x89PNG\r\n\x1a\n':
                    raise ValueError("Invalid PNG signature")
                w = struct.unpack('>I', header[16:20])[0]
                h = struct.unpack('>I', header[20:24])[0]
        size = os.path.getsize(output_path)
        print(f"Image: {w}x{h}, {size} bytes")
        
        assert w == 1024 and h == 1024, f"Wrong dimensions: {w}x{h}"
        assert size <= 1_048_576, f"Too large: {size} bytes"
        print("Gate checks passed!")
    except Exception as e:
        with open("/tmp/verify_error.log", "w") as f:
            f.write(f"Verify error: {e}\n{traceback.format_exc()}")
        sys.exit(1)


if __name__ == "__main__":
    main()