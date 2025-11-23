import xml.etree.ElementTree as ET
import re
from imgtools import img_crop

def find_video_covers(xml_str):
    """
    Parses an Android UI XML string to find bounding boxes of video cover images.

    This function looks for `android.widget.ImageView` elements with resource-id `tv.danmaku.bili:id/cover`.

    Args:
        xml_str (str): The XML string representing the UI hierarchy.

    Returns:
        list[tuple]: A list of 4-tuples, where each tuple represents a bounding box (x1, y1, x2, y2).
    """
    def parse_bounds(bounds_str):
        nums = list(map(int, re.findall(r'\d+', bounds_str)))
        return tuple(nums)  # (x1, y1, x2, y2)

    root = ET.fromstring(xml_str)
    boxes = []

    for node in root.iter('node'):
        if node.attrib.get('class') == 'android.widget.ImageView':
            if node.attrib.get('resource-id') == 'tv.danmaku.bili:id/cover':
                bounds = node.attrib.get('bounds')
                if bounds:
                    box = parse_bounds(bounds)
                    boxes.append(box)
    return boxes

def extract_covers(img, boxes):
    """
    Extracts (crops) image regions based on a list of bounding boxes.

    Args:
        img (PIL.Image.Image): The source image.
        boxes (list[tuple]): A list of bounding boxes (x1, y1, x2, y2).

    Returns:
        list[PIL.Image.Image]: A list of cropped images.
    """
    crops = []
    for box in boxes:
        crop = img_crop(img, box)
        crops.append(crop)
    return crops

def is_similar_to_4_3(box_str, tol=0.05):
    """
    Checks if the aspect ratio of a bounding box is approximately 4:3.
    
    Args:
        box_str (str): A string representing the bounding box bounds (e.g., '[548,966][1065,1353]').
        tol (float, optional): The tolerance for the aspect ratio comparison. Defaults to 0.05.
    
    Returns:
        tuple: A tuple containing:
            - box (tuple): The parsed bounding box coordinates (x1, y1, x2, y2).
            - is_similar (bool): True if the aspect ratio is within the tolerance of 4:3, False otherwise.

    Raises:
        ValueError: If the input string does not contain exactly 4 numbers or if the height is zero.
    """
    # Extract numbers
    #import re
    nums = list(map(int, re.findall(r"\d+", box_str)))
    if len(nums) != 4:
        raise ValueError("Input must contain 4 numbers like [x1,y1][x2,y2]")
    
    x1, y1, x2, y2 = nums
    width = x2 - x1
    height = y2 - y1
    box=(x1, y1, x2, y2)
    if height == 0:
        raise ValueError("Height is zero, invalid box")
    
    ratio = width / height
    target = 4 / 3
    
    return box, abs(ratio - target) <= tol