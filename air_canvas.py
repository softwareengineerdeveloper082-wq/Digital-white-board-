122
import cv2
import numpy as np

# White canvas
canvas = np.ones((700, 1200, 3), dtype=np.uint8) * 255

drawing = False
current_stroke = []
strokes = []

last_x, last_y = -1, -1


def redraw():
    global canvas

    canvas[:] = 255

    for stroke in strokes:
        for i in range(1, len(stroke)):
            cv2.line(
                canvas,
                stroke[i - 1],
                stroke[i],
                (0, 0, 0),
                3
            )


def mouse_draw(event, x, y, flags, param):
    global drawing
    global last_x, last_y
    global current_stroke
    global strokes

    # Start Drawing
    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        current_stroke = [(x, y)]
        last_x, last_y = x, y

    # Draw
    elif event == cv2.EVENT_MOUSEMOVE and drawing:

        cv2.line(
            canvas,
            (last_x, last_y),
            (x, y),
            (0, 0, 0),
            3
        )

        current_stroke.append((x, y))

        last_x, last_y = x, y

    # Finish Stroke
    elif event == cv2.EVENT_LBUTTONUP:

        drawing = False

        if len(current_stroke) > 0:
            strokes.append(current_stroke)

    # Double Click = Undo Last Stroke
    elif event == cv2.EVENT_LBUTTONDBLCLK:

        if len(strokes) > 0:
            strokes.pop()
            redraw()


cv2.namedWindow("Smart Whiteboard")
cv2.setMouseCallback("Smart Whiteboard", mouse_draw)

while True:

    display = canvas.copy()

    cv2.putText(
        display,
        "Draw with Mouse | Double Click = Undo | C = Clear | S = Save | Q = Quit",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (100, 100, 100),
        2
    )

    cv2.imshow("Smart Whiteboard", display)

    key = cv2.waitKey(1) & 0xFF

    # Clear
    if key == ord('c'):
        strokes.clear()
        canvas[:] = 255

    # Save
    elif key == ord('s'):
        cv2.imwrite("drawing.png", canvas)
        print("Saved as drawing.png")

    # Quit
    elif key == ord('q'):
        break

cv2.destroyAllWindows()


