import turtle

# Set up the screen
wn = turtle.Screen()
wn.title("Chess")
wn.bgcolor("black")
wn.setup(width=410, height=405)
wn.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()

square = 50
board_size = 8

start_x = -square * board_size / 2
start_y = square * board_size / 2

# Draw the chessboard
for row in range(board_size):
    for col in range(board_size):
        x = start_x + col * square
        y = start_y - row * square
        t.goto(x, y)
        if (row + col) % 2 == 0:
            t.color("wheat")
        else:
            t.color("sienna")
        t.begin_fill()
        for _ in range(4):
            t.forward(square)
            t.right(90)
        t.end_fill()
        
def draw_piece(col, row, symbol, color="black"):
    x = start_x + col * square + 8
    y = start_y - row * square - 45
    t.goto(x, y)
    # Draw shadow for contrast
    t.color("gray50")
    t.goto(x+1, y-1)
    t.write(symbol, font=("Arial", 28, "normal"))
    # Draw actual piece
    t.color(color)
    t.goto(x, y)
    t.write(symbol, font=("Arial", 28, "normal"))

# Starting positions
back_row_black = ["\u265C", "\u265E", "\u265D", "\u265B", "\u265A", "\u265D", "\u265E", "\u265C"]
back_row_white = ["\u2656", "\u2658", "\u2657", "\u2655", "\u2654", "\u2657", "\u2658", "\u2656"]

# Black pieces
for col in range(8):
    draw_piece(col, 0, back_row_black[col], "black")
    draw_piece(col, 1, "\u265F", "black")

# White pieces
for col in range(8):
    draw_piece(col, 6, "\u2659", "white")
    draw_piece(col, 7, back_row_white[col], "white")

wn.update()
wn.mainloop()