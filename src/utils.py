from dataclasses import fields, replace
import json
from yaml import safe_load

def get_seeds(seed_yaml_file_location: str = "seed_data.yml"):
    with open(seed_yaml_file_location, "r") as f:
        return safe_load(f)


def convert_rec_to_json(rec):
    r = replace(rec)
    for field in fields(r):
        f = r.__dict__[field.name]
        if str(f)[8:17] == '__main__.':
            try:
                r.__dict__[field.name] = f.id
            except:
                r.__dict__[field.name] = str(f)
        if type(f) in ['int', 'float']:
            next
        else:
            r.__dict__[field.name] = str(f)
    return json.dumps(r.__dict__)