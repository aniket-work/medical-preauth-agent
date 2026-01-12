import os
from PIL import Image, ImageDraw, ImageFont
import time

# Ensure images directory exists
os.makedirs("images", exist_ok=True)

# Configuration for the Terminal Animation
WIDTH, HEIGHT = 800, 500
BG_COLOR = (30, 30, 30) # Dark Gray
TEXT_COLOR = (0, 255, 0) # Terminal Green
FONT_SIZE = 16
try:
    FONT = ImageFont.truetype("Courier New.ttf", FONT_SIZE) # Try system font
except:
    FONT = ImageFont.load_default() # Fallback

def create_frame(text_lines, cursor_visible=True):
    img = Image.new('RGB', (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)
    
    y = 20
    for line in text_lines:
        draw.text((20, y), line, fill=TEXT_COLOR, font=FONT)
        y += FONT_SIZE + 5
        
    if cursor_visible:
        # Draw cursor at the end of the last line (roughly)
        last_line_width = 20 
        if text_lines:
             # simple estimation
             last_line_width += len(text_lines[-1]) * (FONT_SIZE * 0.6) 
        draw.rectangle([last_line_width, y-15, last_line_width+10, y], fill=TEXT_COLOR)
        
    return img

def generate_gif():
    print("Generating Animated GIF...")
    frames = []
    
    # 1. Terminal Typing Sequence
    commands = [
        "python main.py",
    ]
    
    logs = [
        "[INFO] MedicalAuthAgent: Starting Autonomous Agent...",
        "[INFO] Policy Analyst: Reading Policy: Lumbar Spine MRI Coverage...",
        "[INFO] Policy Analyst: Extracted 4 Approval Criteria.",
        "[INFO] Clinical Reviewer: Reviewing Patient Notes (PT-2024-8921)...",
        "[INFO] Clinical Reviewer: Findings: Pain>6wks=Yes, Neuro=Yes...",
        "[INFO] Medical Director: Synthesizing Decision...",
        "[INFO] Medical Director: DECISION: APPROVED",
        "[INFO] Medical Director: Confidence: High (98.5%)"
    ]
    
    current_screen = ["user@machine:~$ "]
    
    # Typing the command
    cmd = commands[0]
    for i in range(len(cmd) + 1):
        frame_text = list(current_screen)
        frame_text[-1] += cmd[:i]
        frames.append(create_frame(frame_text, cursor_visible=True))
        
    # Execute (New line)
    current_screen[-1] += cmd
    frames.append(create_frame(current_screen, cursor_visible=False))
    current_screen.append("")
    
    # Streaming logs
    for log in logs:
        current_screen.append(log)
        # Keep only last 20 lines to simulate scrolling
        if len(current_screen) > 20:
            current_screen = current_screen[-20:]
        
        frames.append(create_frame(current_screen, cursor_visible=False))
        # Add a few duplicate frames to "pause" on each log line for readability
        for _ in range(3):
             frames.append(create_frame(current_screen, cursor_visible=False))

    # 2. Show Stats/final table (Simulated by clearing screen and showing result)
    current_screen = [
        "",
        "============== REPORT CARD ==============",
        "Patient ID:    PT-2024-8921",
        "Procedure:     MRI Lumbar Spine (72148)",
        "Status:        APPROVED [✅]",
        "Confidence:    98.5%",
        "Reasoning:     All clinical criteria met.",
        "=========================================",
        "",
        "Process Completed in 0.42s"
    ]
    
    for _ in range(30): # Hold the final result for a while
         frames.append(create_frame(current_screen, cursor_visible=False))
    
    # Save GIF
    frames[0].save(
        "images/title-animation.gif",
        save_all=True,
        append_images=frames[1:],
        duration=100, # ms per frame
        loop=0,
        palette=Image.ADAPTIVE # Mandatory for quality
    )
    print("SUCCESS: Saved to images/title-animation.gif")

if __name__ == "__main__":
    generate_gif()
