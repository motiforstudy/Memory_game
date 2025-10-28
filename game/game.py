from tests.test import out_of_range, already_show


def user_choice (the_matrix_of_numbers : list[list], the_matrix_of_x : list[list] ) -> list[list]:

    the_new_matrix_of_x = the_matrix_of_x

    user_choose_card_vector_1 = int (input ("please choose card vector: "))
    user_choose_card_index_1 = int (input ("please choose card index: "))

    while (out_of_range(user_choose_card_vector_1, user_choose_card_index_1, the_matrix_of_x)) or (already_show(user_choose_card_vector_1, user_choose_card_index_1, the_matrix_of_x)) == True:
        user_choose_card_vector_1 = int(input("please choose card vector: "))
        user_choose_card_index_1 = int(input("please choose card index: "))

    the_show_of_the_card_1 = the_matrix_of_numbers[user_choose_card_vector_1]
    print(the_show_of_the_card_1[user_choose_card_index_1])

    user_choose_card_vector_2 = int (input ("please choose card vector: "))
    user_choose_card_index_2 = int (input ("please choose card index: "))

    while (out_of_range(user_choose_card_vector_2, user_choose_card_index_2, the_matrix_of_x)) or (already_show(user_choose_card_vector_2, user_choose_card_index_2, the_matrix_of_x)) == True:
        user_choose_card_vector_2 = int(input("please choose card vector: "))
        user_choose_card_index_2 = int(input("please choose card index: "))

    the_show_of_the_card_2 = the_matrix_of_numbers[user_choose_card_vector_2]
    print(the_show_of_the_card_2[user_choose_card_index_2])


    the_show_of_the_card_in_x_1 = the_matrix_of_numbers[user_choose_card_vector_1]
    the_show_of_the_card_in_x_2 = the_matrix_of_numbers[user_choose_card_vector_2]
    enter_to_x_matrix_1 = the_show_of_the_card_in_x_1[user_choose_card_index_1]
    enter_to_x_matrix_2 = the_show_of_the_card_in_x_2[user_choose_card_index_2]
    change_the_x_matrix_1 = user_choose_card_vector_1
    change_the_x_matrix_2 = user_choose_card_vector_2

    if the_show_of_the_card_1[user_choose_card_index_1] == the_show_of_the_card_2[user_choose_card_index_2]:

        the_new_matrix_of_x[change_the_x_matrix_1][user_choose_card_index_1] = the_show_of_the_card_1[user_choose_card_index_1]
        the_new_matrix_of_x[change_the_x_matrix_2][user_choose_card_index_2]  = the_show_of_the_card_2[user_choose_card_index_2]

    else:

        print("wrong!")




    return the_new_matrix_of_x