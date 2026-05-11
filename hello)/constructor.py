from json import dump

import argparse
import shutil
import os

def setupIt():
    parser = argparse.ArgumentParser()

    parser.add_argument("--version")
    parser.add_argument("--direction")

    args = parser.parse_args()

    if not os.path.isfile(args.direction) or not str(args.direction).endswith('.py'):
        print('Мийте ноги лягайте спати!\nМає бути Python файл з розширенням ".py" в --direction')
        return

    if os.path.isdir('appforclient'):
        shutil.rmtree('appforclient')

    os.mkdir('appforclient')

    with open('appforclient/info.json', 'w') as info_file:
        info = {
            "APPVESION": args.version,
            "APPLASTUPDATE": "empty",
        }
        
        dump(obj=info, fp=info_file)

    shutil.copy(args.direction, 'appforclient/thefile.py')

if __name__ == "__main__":
    setupIt()