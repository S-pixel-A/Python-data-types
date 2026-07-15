name=input("Enter your real name, Agent: ")
gadget=input("Enter your favorite gadget: ")
agent_number= 7
speed_rating= 9.5
mission_count= 15
height_m= 1.75
is_active= True
print("Name:", name, "Type:", type(name))
print("Gadget:", gadget, "Type:", type(gadget))
print("Agent Number:", agent_number, "Type:", type(agent_number))
print("Speed Rating:", speed_rating, "Type:", type(speed_rating))
print("Mission Count:", mission_count, "Type:", type(mission_count))
print("Height (m):", height_m, "Type:", type(height_m))
print("Is Active:", is_active, "Type:", type(is_active))
agent_number_text= str(agent_number)
mission_count_text= str(mission_count)
speed_rating_text= str(speed_rating)
status_text= str(is_active)
print("Agent Number as text:", agent_number_text, "->type:", type(agent_number_text))
print("Mission Count as text:", mission_count_text, "->type:", type(mission_count_text))
print("Speed Rating as text:", speed_rating_text, "->type:", type(speed_rating_text))
print("Is Active as text:", status_text, "->type:", type(status_text))
first_three = name[0:3]
last_letter = name[-1:]
code_name = first_three + last_letter
print("First 3 Letters:", first_three)
print("Last Letter of name:", last_letter)
print(" Secret Code Name:", code_name)



