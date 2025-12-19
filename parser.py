from pathlib import Path

data = Path("data/")
cleaned_data = Path("data/data.csv")

def is_dialogue(line):
    line_stripped = line.strip()
    dialogue_keywords = ["INT:", "EXT:", "CUT TO:", "FADE IN:", "FADE OUT:", "DISSOLVE TO:", "ESTABLISHING:"]

    if not line_stripped:
        return False
    if any(line_stripped.startswith(keyword) for keyword in dialogue_keywords):
        return False
    if ":" not in line_stripped:
        return False
    if line_stripped.startswith("(") and line_stripped.endswith(")"):
        return False
    if line_stripped.startswith("[") and line_stripped.endswith("]"):
        return False
    return True


def parse_data():
    counter = 0
    with open(cleaned_data, "w") as f:
        pass

    with open(cleaned_data,"a") as f:
        f.write("Text|Tag|Episode\n")

    for item in data.iterdir():
        if item.is_dir():
            for episode in item.iterdir():
                with open(episode, "r") as infile:
                    lines = infile.readlines()
                with open(cleaned_data, 'a') as outfile:
                    for line in lines:
                        if is_dialogue(line):
                            i = line.index(":")
                            formatted = line[:i].strip().upper()
                            extra_space = formatted.find(" ")
                            tag = line[:extra_space].upper() if extra_space != -1 else formatted

                            i += 1

                            while line[i] == " ":
                                i += 1
                            
                            text = line[i:len(line) - 2]
                            season = item.name[6]
                            num_episode = "0" + episode.name[1] if (len(episode.name) == 6) else episode.name[1:3]
                            outfile.write(text + "|" + tag + "|" + "S0" + season + "E" + num_episode + "\n")
                        else:
                            counter += 1
    print(counter)

if __name__ == "__main__":
    parse_data()