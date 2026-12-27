from PIL import Image, ImageDraw

# Create brain mask image - side view facing left
width, height = 800, 600
img = Image.new('RGB', (width, height), 'white')
draw = ImageDraw.Draw(img)

# Draw brain shape filled with black (dark area = allowed for text)
# Main cerebrum (large rounded shape)
brain_path = [
    # Frontal lobe (left front)
    (150, 300), (150, 250), (160, 200), (180, 160), (210, 130),
    # Top of brain
    (250, 110), (300, 90), (350, 85), (400, 85), (450, 90),
    (500, 100), (550, 115), (600, 140),
    # Back top
    (640, 170), (670, 210), (690, 250),
    # Occipital (back of head)
    (695, 290), (695, 330), (690, 370), (680, 410),
    # Back lower (towards cerebellum)
    (670, 450), (650, 480), (620, 500),
    # Cerebellum area
    (590, 515), (550, 525), (520, 528), (490, 525),
    # Brain stem
    (480, 520), (470, 510), (465, 490), (462, 470),
    # Lower front connection
    (460, 450), (455, 420), (445, 390), (430, 360),
    # Front lower curve
    (410, 340), (380, 330), (340, 325), (300, 330),
    (260, 345), (220, 365), (190, 380), (170, 370),
    (155, 345), (150, 320)
]

draw.polygon(brain_path, fill='black')

# Save the mask
img.save('theme-lav/static/images/brain-mask.png')
print("Brain mask created successfully")
