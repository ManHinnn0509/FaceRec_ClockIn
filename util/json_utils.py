import json
import requests as req

def updateJsonFile(p, key, value) -> bool:
    encoding = "utf-8"
    try:

        # Avoid dupelicate entry
        if not (isinstance(key, str)):
            key = str(key)

        f = open(p, 'r', encoding=encoding)
        data = f.read()
        f.close()

        data = json.loads(data)
        data[key] = value

        s = json.dumps(data, indent=4)
        # print(s)
        
        f = open(p, 'w+', encoding=encoding)
        f.write(s)
        f.close()

        return True
    except:
        return False

def readJSON_File(p: str, encoding="utf-8"):
    """
        Reads a json file's content from given path
        None will be returned if exception caught
    """
    try:
        with open(p, "r", encoding=encoding) as f:
            return json.load(f)
    except Exception as e:
        # print(e)
        return None

def writeJSON_File(p: str, d: dict):
    try:
        with open(p, 'w+', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=4)
        return True
    except:
        return False

# This should be useful as a script
# But I'm just gonna put this here first
def beautifyJSON_File(p) -> bool:
    try:
        s = None

        # Read content to str from file
        with open(p, "r", encoding="utf-8") as f:
            s = f.read()
        
        # str -> dict
        data = json.loads(s)

        # dict -> str (beautified str dict)
        s = json.dumps(data, indent=4)

        # Output...
        with open(p, "w+", encoding="utf-8") as f:
            f.write(s)
        
        return True
    except:
        return False