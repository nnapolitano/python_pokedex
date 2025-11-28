# Asking for the list of pokemon that are available.
print("Enter the generation of pokemon:")
# setting variable rather than taking user input for easy debugging.
usr_file_input_name = "gen1.txt"
# usr_file_input_name = input()

print("enter lower bound pokemon name")
# setting variable rather than taking user input for easy debugging.
lower_bound_pokemon = "Blastoise"
# lower_bound_pokemon = input() + "\n"

print("enter upper bound pokemon name")
upper_bound_pokemon = "Ditto"
# upper_bound_pokemon = input() + "\n"

print("enter a pokemon to find")
pokemon_to_find = "Mew"
# pokemon_to_find = input() + "\n"


# open and read the file
pokedex_file = open(usr_file_input_name, "r")

# using read().splitlines() to avoid linebreaks (/n)
pokedex_list = pokedex_file.read().splitlines()

# convert from pokemon name to pokedex_num
try:
    lower_bound_pokedex_num = pokedex_list.index(lower_bound_pokemon)
except ValueError:
    # if lower bound pokemon dosnt exist, set to 0
    lower_bound_pokedex_num = 0
try:
    upper_bound_pokedex_num = pokedex_list.index(upper_bound_pokemon)
except ValueError:
    # if upper bound pokemon dosnt exist, set to length of list
    upper_bound_pokedex_num = len(pokedex_list)

# differnt ways to do this, but I'm assuming youre supposed to use the range() function
filtered_pokedex_list = [pokedex_list[i] for i in range(lower_bound_pokedex_num, upper_bound_pokedex_num)]

# print results to user
if pokemon_to_find in filtered_pokedex_list:
    print(pokemon_to_find, f" - in range")
else:
    print(pokemon_to_find, f" - not in range")

pokedex_file.close()



# Issues with the above code:
# Case sensitive, must match what is in the file exactly.
# No error handling for file not found
# No Unit Tests (i can make some to demo with you though - just ran out of time)
# Indexes start at 0 - data formmated to fix this rather than fixing in code (adding MissingNo as pkmn0)
# Could be improved by joining seperate lists of pokemon generations, rather than large inclusive lists with repetitive data.