from board.create_board import make_board, create_couple, mixing, turn_over_the_card
from game.game import user_choice




create_the_board = make_board()
create_couples = create_couple(create_the_board)
mix_the_board = mixing(create_couples)
print(mix_the_board)
turn_over_the_matrix = turn_over_the_card(mix_the_board)
print(turn_over_the_matrix)
user_choices = user_choice(mix_the_board, turn_over_the_matrix)
print(user_choices)
counter = 1
while user_choices:
    for i in user_choices:
        for x in i:
            if x == "x":
                user_choices = user_choice(mix_the_board, turn_over_the_matrix)
                print(user_choices)
                counter += 1
            else:
                break

    break
print("you win. tou take", counter, "chances")