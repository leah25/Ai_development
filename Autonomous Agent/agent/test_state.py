from state import *


state = create_state("Calculate the current time and generate passowrd?")
print('Initial State:')
print(state)

add_action(state, "generate_password")

record_observation(state, "generate_password", "Generated a new password.")
print('\nState after adding action and recording observation:')
print(state)    

next_step(state)

print('\nState after moving to the next step:')
print(state)

finish(state, "Generated a new password . The current time is 2023-06-15 10:30:00.")
print('\nFinal State after finishing:')
print(state)    


