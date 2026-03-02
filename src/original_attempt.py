from PIL import Image, ImageDraw, ImageFont


def main():
    # Load the image (adjust filename as needed)
    img = Image.open("lego_instructions.png").convert("RGB")
    draw = ImageDraw.Draw(img)

    # Hardcoded bounding boxes for each step (x1, y1, x2, y2)
    # These boxes enclose the step illustrations on the left and right columns.
    steps = [
        ("Step 1", (10, 400, 540, 715)),
        ("Step 2", (20, 720, 470, 1030)),
        ("Step 3", (20, 1015, 470, 1360)),
        ("Step 4", (20, 1365, 725, 1687)),
        ("Step 5", (700, 20, 1160, 290)),
        ("Step 6", (700, 260, 1160, 640)),
        ("Step 7", (700, 700, 1160, 1025)),
        ("Step 8", (700, 1040, 1160, 1360)),
        ("Step 9", (700, 1325, 1160, 1687)),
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
