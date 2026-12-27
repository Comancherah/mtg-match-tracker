from PIL import Image, ImageDraw

sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
img = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

# Outer dark slate d20/hexagon shield + gold border
hexagon = [(128, 14), (232, 72), (232, 184), (128, 242), (24, 184), (24, 72)]
draw.polygon(hexagon, fill="#1E2430", outline="#D4AF37", width=12)

# Inner d20 triangle facet lines (subtle slate highlight)
draw.line([(128, 14), (128, 242)], fill="#2D3748", width=4)
draw.line([(24, 72), (232, 184)], fill="#2D3748", width=4)
draw.line([(232, 72), (24, 184)], fill="#2D3748", width=4)

# Three ascending win-rate bars (Azorius Blue, Simic Emerald, Orzhov Gold)
draw.rounded_rectangle([(62, 142), (94, 194)], radius=6, fill="#3B82F6")
draw.rounded_rectangle([(112, 110), (144, 194)], radius=6, fill="#10B981")
draw.rounded_rectangle([(162, 76), (194, 194)], radius=6, fill="#F59E0B")

# Rising white trend line + dot
draw.line([(78, 128), (128, 96), (178, 62)], fill="#F8FAFC", width=8)
draw.ellipse([(170, 54), (186, 70)], fill="#F8FAFC")

img.save("tracker_preview.png", format="PNG")

img.save("tracker.ico", format="ICO", sizes=sizes)
print("Saved tracker.ico successfully!")
