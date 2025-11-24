#!/usr/bin/env python3
import os
import re
import subprocess
import sys
import json
import logging
from parsemrz import parse

logging.basicConfig(level=logging.DEBUG, filename='python.log', filemode='a', format='%(asctime)s - %(levelname)s - %(message)s')

def ExtractData(filepath):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    abs_filepath = os.path.abspath(filepath)

    logging.debug(f"Script directory: {script_dir}")
    logging.debug(f"Absolute image filepath: {abs_filepath}")

    try:
        node_command = ["node", os.path.join(script_dir, "run/getMrz.js"), "--file", abs_filepath]
        logging.debug(f"Running command: {' '.join(node_command)}")
        subprocess.run(node_command, cwd=script_dir, check=False, stderr=subprocess.PIPE)
    except subprocess.CalledProcessError as e:
        logging.error(f"Error running getMrz.js: {e}")

    file_name = os.path.basename(filepath)
    file_name, _ = os.path.splitext(file_name)
    file_name = file_name + ".png"

    out_dir = os.path.join(os.path.dirname(abs_filepath), "out")
    crop_dir = os.path.join(out_dir, "crop")
    crop_filepath = os.path.join(crop_dir, file_name)

    logging.debug(f"Expecting cropped image at: {crop_filepath}")

    if not os.path.exists(crop_filepath):
        logging.error("Cropped image not found.")
        return {"error": "Could not find cropped image. MRZ detection likely failed."}

    try:
        node_command = ["node", os.path.join(script_dir, "run/readMrz.js"), "--file", crop_filepath]
        logging.debug(f"Running command: {' '.join(node_command)}")
        result = subprocess.run(node_command, cwd=script_dir, capture_output=True, text=True, check=True)
    except subprocess.CalledProcessError as e:
        logging.error(f"Error running readMrz.js: {e.output}")
        return {"error": "Failed to read MRZ data from cropped image."}


    result_stdout = result.stdout
    start_mrz_index = result_stdout.find('mrz:')

    if start_mrz_index != -1:
        start_bracket_index = result_stdout.find('[', start_mrz_index)
        end_bracket_index = result_stdout.find(']', start_mrz_index)

        if start_bracket_index != -1 and end_bracket_index != -1:
            mrz_text = result_stdout[start_bracket_index + 1: end_bracket_index]
        else:
            return {"error": "Could not find MRZ data in the image."}
    else:
        return {"error": "Could not find MRZ data in the image."}

    cleaned_result = re.sub(r'\\x1b\\[\\d+m', '', mrz_text).strip()
    result_list = cleaned_result.split(',')
    cleaned_list = [element.strip().strip("'") for element in result_list]
    return cleaned_list

if __name__ == '__main__':
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
        mrz_data = ExtractData(filepath)
        if isinstance(mrz_data, dict) and "error" in mrz_data:
             print(json.dumps(mrz_data))
        else:
            parsed_data = parse(mrz_data)
            print(json.dumps(parsed_data))
    else:
        print(json.dumps({"error": "No filepath provided."}))
