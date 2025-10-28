



def out_of_range (the_user_choice_of_vector, the_user_choice_index , matrix) -> bool:

    if the_user_choice_of_vector >= len(matrix):

        print("please choose card in the range")
        return True

    elif the_user_choice_index >= len(matrix):

        print("please choose card in the range")
        return True


def already_show (the_user_choice_of_vector, the_user_choice_index, the_x_matrix) -> bool:

    the_vector = the_x_matrix[the_user_choice_of_vector]

    if the_vector[the_user_choice_index] != "x":

        print("please choose unrevealed")
        return True