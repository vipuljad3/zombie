def parse_user_input(file_path:str):
    ## Reads a text file with : as seperator and returns a dict.
    file_dict = {}
    with open(file_path, 'r') as f:
        for line in f:
            # Split the line at the first colon and strip leading/trailing whitespace
            key, value = line.strip().split(':', 1)
            file_dict[key.strip()] = value.strip()
    return file_dict