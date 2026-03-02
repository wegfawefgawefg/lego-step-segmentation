from PIL import Image, ImageDraw, ImageFont


def main():
    # Load the image (adjust filename as needed)
    img = Image.open("lego_instructions.png").convert("RGB")
    draw = ImageDraw.Draw(img)

    # Hardcoded bounding boxes for each step (x1, y1, x2, y2)
    # These boxes enclose the step illustrations on the left and right columns.
    steps = [
        ("Step 1", (30, 130, 450, 220)),
        ("Step 2", (30, 220, 450, 300)),
        ("Step 3", (30, 300, 450, 390)),
        ("Step 4", (30, 390, 450, 480)),
        ("Step 5", (480, 60, 1000, 160)),
        ("Step 6", (480, 160, 1000, 260)),
        ("Step 7", (480, 260, 1000, 360)),
        ("Step 8", (480, 360, 1000, 460)),
        ("Step 9", (480, 460, 1000, 560)),
    ]

    font = ImageFont.load_default()

    for label, (x1, y1, x2, y2) in steps:
        draw.rectangle([x1, y1, x2, y2], outline="red", width=3)
        draw.text((x1 + 5, y1 + 5), label, fill="red", font=font)

    # Show or save result
    img.show()
    # img.save("lego_labeled_steps.jpg")


if __name__ == "__main__":
    main()
