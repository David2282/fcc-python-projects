full_dot = '●'
empty_dot = '○'
def create_character(character_name, strength, intelligence, charisma):
    if not isinstance(character_name, str):
        return 'The character name should be a string'
    elif len(character_name) >10:
        return 'The character name is too long'
    elif ' ' in character_name:
        return 'The character name should not contain spaces'
    elif not all(isinstance(stat, int) for stat in [strength, intelligence, charisma]):
        return 'All stats should be integers'
    elif any(stat < 1 for stat in [strength,intelligence, charisma]):
        return 'All stats should be no less than 1'
    elif any(stat > 4 for stat in [strength, intelligence, charisma]):
        return 'All stats should be no more than 4'
    elif strength + intelligence + charisma != 7:
        return 'The character should start with 7 points'

    str_line = f"STR {full_dot * strength}{empty_dot * (10 - strength)}"
    int_line = f"INT {full_dot * intelligence}{empty_dot * (10 - intelligence)}"
    cha_line = f"CHA {full_dot * charisma}{empty_dot * (10 - charisma)}"
    return f"{character_name}\n{str_line}\n{int_line}\n{cha_line}"

    ## The Loop way
    #stats = {'STR' : strength, 'INT' : intelligence, 'CHA' : charisma}
    #lines = [character_name]
    #for label, value in stats.items():
    #    dots = full_dot * value + empty_dot * (10 - value)
    #    lines.append(f"{label} {dots}")
    
    #return '\n'.join(lines)
