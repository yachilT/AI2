
def base_heuristic(curr_state):
    #add code here 
    current_player = curr_state.get_curr_player()

    curr_state.set_curr_player(1)
    player_1_counter = len(curr_state.get_moves())

    curr_state.set_curr_player(2)
    player_2_counter = len(curr_state.get_moves())

    curr_state.set_curr_player(current_player)

    return player_1_counter - player_2_counter


def advanced_heuristic(curr_state):
    return 0
