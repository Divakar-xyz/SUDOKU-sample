import tkinter as tk
from tkinter import messagebox

# Define the Sudoku grid size
GRID_SIZE = 9

# Predefined Sudoku puzzle (0 represents empty cells)
initial_puzzle = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

# Tkinter app class
class SudokuSolverApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver")

        # Initialize Sudoku board with 9x9 entries
        self.entries = [[tk.Entry(root, width=2, font=("Arial", 18), justify="center") for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                self.entries[i][j].grid(row=i, column=j, padx=1, pady=1)

                # Apply thicker borders for 3x3 subgrids
                if i % 3 == 0:
                    self.entries[i][j].grid(row=i, column=j, pady=(5, 1))
                if j % 3 == 0:
                    self.entries[i][j].grid(row=i, column=j, padx=(5, 1))

        # Load the predefined puzzle on startup
        self.load_initial_puzzle()

        # Buttons for solving, clearing the board, and checking input
        self.solve_button = tk.Button(root, text="Solve", command=self.solve_board, font=("Arial", 14))
        self.solve_button.grid(row=GRID_SIZE + 1, column=0, columnspan=4)

        self.clear_button = tk.Button(root, text="Clear", command=self.clear_board, font=("Arial", 14))
        self.clear_button.grid(row=GRID_SIZE + 1, column=5, columnspan=4)

        self.check_button = tk.Button(root, text="Check", command=self.check_value, font=("Arial", 14))
        self.check_button.grid(row=GRID_SIZE + 2, column=0, columnspan=4)

    def load_initial_puzzle(self):
        # Load the predefined puzzle into the board
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if initial_puzzle[i][j] != 0:
                    self.entries[i][j].insert(0, initial_puzzle[i][j])
                    self.entries[i][j].config(state="disabled")  # Disable cells that are pre-filled

    def get_board(self):
        # Retrieve the current state of the board from entries
        board = []
        for i in range(GRID_SIZE):
            row = []
            for j in range(GRID_SIZE):
                value = self.entries[i][j].get()
                if value.isdigit():
                    row.append(int(value))
                else:
                    row.append(0)
            board.append(row)
        return board

    def set_board(self, board):
        # Set the board entries to the provided solution
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if initial_puzzle[i][j] == 0:  # Only set values for cells that were empty in the initial puzzle
                    self.entries[i][j].delete(0, tk.END)
                    self.entries[i][j].insert(0, board[i][j])

    def is_valid(self, board, row, col, num):
        # Check if placing 'num' at (row, col) is valid in the current board
        for i in range(GRID_SIZE):
            if board[row][i] == num or board[i][col] == num:
                return False
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(3):
            for j in range(3):
                if board[start_row + i][start_col + j] == num:
                    return False
        return True

    def solve_sudoku(self, board):
        # Backtracking algorithm to solve the Sudoku
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                if board[row][col] == 0:
                    for num in range(1, 10):
                        if self.is_valid(board, row, col, num):
                            board[row][col] = num
                            if self.solve_sudoku(board):
                                return True
                            board[row][col] = 0  # Backtrack
                    return False
        return True

    def solve_board(self):
        # Solve button functionality
        board = self.get_board()
        if self.solve_sudoku(board):
            self.set_board(board)
            messagebox.showinfo("Sudoku Solver", "Sudoku solved successfully!")
        else:
            messagebox.showwarning("Sudoku Solver", "No solution exists for the given Sudoku.")

    def clear_board(self):
        # Clear the board
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                self.entries[i][j].config(state="normal")  # Enable all cells
                self.entries[i][j].delete(0, tk.END)
        self.load_initial_puzzle()  # Reload the initial puzzle

    def check_value(self):
        # Check the value entered in the selected cell
        selected_row = self.get_selected_row_col()[0]
        selected_col = self.get_selected_row_col()[1]
        entered_value = self.entries[selected_row][selected_col].get()

        if entered_value.isdigit():
            entered_value = int(entered_value)
            # Check if the entered value is correct
            if self.is_valid(initial_puzzle, selected_row, selected_col, entered_value):
                messagebox.showinfo("Check Value", "The entered value is correct!")
            else:
                messagebox.showwarning("Check Value", "The entered value is incorrect!")
        else:
            messagebox.showwarning("Check Value", "Please enter a valid number (1-9).")

    def get_selected_row_col(self):
        # Get the row and column of the selected cell
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if self.entries[i][j].focus_get() == self.entries[i][j]:
                    return i, j
        return None, None  # Return None if no cell is selected

# Main function to initialize the app
def main():
    root = tk.Tk()
    app = SudokuSolverApp(root)
    root.mainloop()

# Run the main function
if __name__ == "__main__":
    main()
