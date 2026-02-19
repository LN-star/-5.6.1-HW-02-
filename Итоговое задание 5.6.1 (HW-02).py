def print_board(board):
    """Функция для вывода игрового поля на экран"""
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


def check_winner(board, player):
    """Проверяет, выиграл ли игрок"""
    # Проверка строк
    for i in range(3):
        if all(cell == player for cell in board[i]):
            return True

    # Проверка столбцов
    for j in range(3):
        if all(board[i][j] == player for i in range(3)):
            return True

    # Диагонали
    if all(board[i][i] == player for i in range(3)) or \
            all(board[i][2 - i] == player for i in range(3)):
        return True

    return False


def is_draw(board):
    """Проверяет, ничья ли это"""
    return all(cell != ' ' for row in board for cell in row)


def main():
    board = [[' ' for _ in range(3)] for _ in range(3)]
    current_player = 'X'

    while True:
        print_board(board)

        # Ввод координат игроком
        try:
            row = int(input(f"Игрок {current_player}, введите номер строки (0-2): "))
            col = int(input(f"Введите номер столбца (0-2): "))
        except ValueError:
            print("Неверный ввод! Попробуйте ещё раз.")
            continue

        if row not in range(3) or col not in range(3):
            print("Координаты должны быть от 0 до 2!")
            continue

        if board[row][col] != ' ':
            print("Клетка уже занята! Выберите другую.")
            continue

        board[row][col] = current_player

        if check_winner(board, current_player):
            print_board(board)
            print(f"Победил игрок {current_player}!")
            break

        elif is_draw(board):
            print_board(board)
            print("Ничья!")
            break

        current_player = 'O' if current_player == 'X' else 'X'  # Смена игрока


if __name__ == "__main__":
    main()
