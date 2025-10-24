"""
Core Methods (Direct) for OCR-based UI Automation
=================================================

This module replicates Methods.py but eliminates CSV-based flows. Instead,
callers pass text values as parameters to perform actions like finding text,
clicking relative to it, and typing values.
"""

import os
import time
import cv2
import numpy as np
import pyautogui
from google.cloud import vision
from google.cloud.vision_v1 import types
import win32gui
import win32con
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException
import tempfile
import glob
import re

# Configuration constants
WORD_COMBINE_X_THRESHOLD = 80
WORD_COMBINE_Y_THRESHOLD = 8
VERBOSE = False

# Set Google Vision credentials (update path as needed)
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"C:\Gemini Keys\gen-lang-client-0509790100-26c03ed6f35b.json"


# ============================================================================
# UTILITY METHODS
# ==========================================================================

def parent_dir_path(filename, base_dir=None):
    """Get path for screenshot directory with filename"""
    if base_dir is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
    screenshot_dir = os.path.join(base_dir, "Screenshots")
    try:
        os.makedirs(screenshot_dir, exist_ok=True)
    except Exception:
        pass
    return os.path.join(screenshot_dir, filename)


def clean_screenshots_dir(base_dir=None):
    """Clean the screenshots directory"""
    if base_dir is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
    screenshot_dir = os.path.join(base_dir, "Screenshots")
    try:
        if os.path.isdir(screenshot_dir):
            for name in os.listdir(screenshot_dir):
                p = os.path.join(screenshot_dir, name)
                if os.path.isfile(p):
                    try:
                        os.remove(p)
                    except Exception:
                        pass
        else:
            os.makedirs(screenshot_dir, exist_ok=True)
    except Exception:
        pass


def normalize_phrase(s: str) -> str:
    """Normalize text for comparison by removing special characters and converting to lowercase"""
    try:
        s = (s or "").lower()
        s = re.sub(r"[^a-z0-9]+", " ", s)
        s = re.sub(r"\s+", " ", s).strip()
        return s
    except Exception:
        return (s or "").strip().lower()


def extract_first_number(text):
    """Extract the first number from text"""
    try:
        m = re.search(r"[-+]?\d[\d,]*\.?\d*", text)
        if m:
            return m.group(0).replace(",", "")
        return None
    except Exception:
        return None


# ============================================================================
# SCREENSHOT METHODS
# ==========================================================================

def capture_screenshot(file_path, delay=1.0):
    """Capture full screen screenshot"""
    time.sleep(delay)
    screenshot = pyautogui.screenshot()
    screenshot.save(file_path)
    return file_path


def capture_focused_window_screenshot(file_path, delay=2.0):
    """Capture screenshot of only the focused window"""
    try:
        time.sleep(delay)
        hwnd = win32gui.GetForegroundWindow()
        if hwnd == 0:
            print("⚠️ No focused window found, falling back to full screen")
            return capture_screenshot(file_path)
        
        rect = win32gui.GetWindowRect(hwnd)
        x, y, x2, y2 = rect
        screenshot = pyautogui.screenshot(region=(x, y, x2-x, y2-y))
        screenshot.save(file_path)
        print(f"🔍 Captured focused window screenshot: {x},{y} to {x2},{y2}")
        return file_path
    except Exception as e:
        print(f"⚠️ Failed to capture focused window, using full screen: {e}")
        return capture_screenshot(file_path)


# ============================================================================
# OCR METHODS
# ==========================================================================

def detect_text(image_path):
    """Detect text in image using Google Vision API"""
    client = vision.ImageAnnotatorClient()
    with open(image_path, "rb") as image_file:
        content = image_file.read()
    image = types.Image(content=content)
    response = client.text_detection(image=image)
    return response.text_annotations


def get_center(vertices):
    """Get center coordinates from bounding poly vertices"""
    sum_x = sum(v.x for v in vertices)
    sum_y = sum(v.y for v in vertices)
    return int(sum_x / len(vertices)), int(sum_y / len(vertices))


def combine_nearby_words(words, x_threshold=50, y_threshold=5):
    """Combine nearby words into phrases based on proximity"""
    if not words:
        return []
    word_data = []
    for word in words:
        try:
            cx, cy = get_center(word.bounding_poly.vertices)
            word_data.append((cx, cy, word.description.strip(), word))
        except Exception:
            continue
    word_data.sort(key=lambda w: (w[1], w[0]))
    combined_groups = []
    current_group = []
    for word in word_data:
        if not current_group:
            current_group = [word]
            continue
        last_word = current_group[-1]
        x_diff = abs(word[0] - last_word[0])
        y_diff = abs(word[1] - last_word[1])
        if x_diff <= x_threshold and y_diff <= y_threshold:
            current_group.append(word)
        else:
            if current_group:
                combined_groups.append(current_group)
            current_group = [word]
    if current_group:
        combined_groups.append(current_group)
    result = []
    for group in combined_groups:
        if len(group) == 1:
            x, y, text, original = group[0]
            result.append((x, y, text, [original]))
        else:
            avg_x = sum(w[0] for w in group) // len(group)
            avg_y = sum(w[1] for w in group) // len(group)
            combined_text = " ".join(w[2] for w in group)
            original_words = [w[3] for w in group]
            if len(group) > 1 and VERBOSE:
                print(f"Combined: {' + '.join(w[2] for w in group)} -> '{combined_text}' @ ({avg_x},{avg_y})")
            result.append((avg_x, avg_y, combined_text, original_words))
    return result


def build_y_axis_combined_strings(words, y_threshold=18):
    """Build combined strings by grouping words on the same Y-axis"""
    tokens = []
    for w in words:
        try:
            cx, cy = get_center(w.bounding_poly.vertices)
            desc = (w.description or '').strip()
            if desc:
                tokens.append((cx, cy, desc, w))
        except Exception:
            continue
    tokens.sort(key=lambda t: t[1])
    rows = []
    current = []
    last_y = None
    for t in tokens:
        if last_y is None or abs(t[1] - last_y) <= y_threshold:
            current.append(t)
            last_y = t[1] if last_y is None else (last_y + t[1]) / 2.0
        else:
            if current:
                current.sort(key=lambda k: k[0])
                rows.append(" ".join(x[2] for x in current))
            current = [t]
            last_y = t[1]
    if current:
        current.sort(key=lambda k: k[0])
        rows.append(" ".join(x[2] for x in current))
    return rows


# ============================================================================
# TEXT FINDING METHODS
# ==========================================================================

def find_field_by_words(field, texts, x_threshold=None, y_threshold=None):
    """Find field by matching words with proximity"""
    if x_threshold is None:
        x_threshold = WORD_COMBINE_X_THRESHOLD
    if y_threshold is None:
        y_threshold = WORD_COMBINE_Y_THRESHOLD
        
    words = field.lower().split()
    best_match = None
    best_score = float("inf")

    combined_words = combine_nearby_words(texts, x_threshold=x_threshold, y_threshold=y_threshold)
    for cx, cy, combined_text, original_words in combined_words:
        if combined_text.lower() == field.lower():
            return (cx, cy), original_words

    for i in range(len(texts)):
        current, score = [], 0
        base_y = int((texts[i].bounding_poly.vertices[0].y + texts[i].bounding_poly.vertices[2].y) / 2)
        last_x = texts[i].bounding_poly.vertices[0].x
        word_idx = 0
        for j in range(i, len(texts)):
            word = texts[j].description.lower()
            tx = texts[j].bounding_poly.vertices[0].x
            ty = texts[j].bounding_poly.vertices[0].y
            if word == words[word_idx] and abs(ty - base_y) < 45 and abs(tx - last_x) < 180:
                current.append(texts[j])
                last_x = tx
                word_idx += 1
                if word_idx == len(words):
                    break
            else:
                break
        if len(current) == len(words):
            for k in range(1, len(current)):
                prev = get_center(current[k - 1].bounding_poly.vertices)
                curr = get_center(current[k].bounding_poly.vertices)
                score += abs(curr[0] - prev[0]) + abs(curr[1] - prev[1])
            if score < best_score:
                best_score = score
                best_match = current
    if best_match:
        avg_x = sum(get_center(e.bounding_poly.vertices)[0] for e in best_match) // len(best_match)
        avg_y = sum(get_center(e.bounding_poly.vertices)[1] for e in best_match) // len(best_match)
        return (avg_x, avg_y), best_match
    return None


def find_exact_text_on_screen(target_text, words):
    """Find exact text match on screen"""
    for word in words:
        if target_text in word.description:
            cx, cy = get_center(word.bounding_poly.vertices)
            return (cx, cy)
    return None


def find_full_phrase_containing_subpart(words, subpart):
    """Find full phrase containing a subpart"""
    if not words or not subpart:
        return None, None
    sub_norm = normalize_phrase(subpart)
    combined = combine_nearby_words(words, x_threshold=WORD_COMBINE_X_THRESHOLD, y_threshold=WORD_COMBINE_Y_THRESHOLD)
    for cx, cy, combined_text, _orig in [(c[0], c[1], c[2], c[3]) for c in combined]:
        if sub_norm and normalize_phrase(combined_text).find(sub_norm) != -1:
            return combined_text, (cx, cy)
    lines = build_y_axis_combined_strings(words)
    for line in lines:
        if sub_norm and normalize_phrase(line).find(sub_norm) != -1:
            return line, None
    return None, None


def find_text_with_multiple_strategies(target_text, words, debug_name="Text Search"):
    """Find text using multiple strategies for robustness"""
    coords = None
    coords = find_exact_text_on_screen(target_text, words)
    if coords is None:
        target_lower = target_text.lower()
        for word in words:
            if target_lower in (word.description or "").lower():
                cx, cy = get_center(word.bounding_poly.vertices)
                coords = (cx, cy)
                break
    if coords is None:
        found = find_field_by_words(target_text, words)
        if found:
            coords, _ = found
    if coords:
        print(f"✅ {debug_name}: Found '{target_text}' at {coords}")
    else:
        print(f"❌ {debug_name}: Could not find '{target_text}' with any matching strategy")
        if VERBOSE:
            print(f"🔍 Debug - All detected text elements:")
            for i, word in enumerate(words[:10]):
                print(f"  {i+1}: '{word.description}' at {get_center(word.bounding_poly.vertices)}")
            if len(words) > 10:
                print(f"  ... and {len(words) - 10} more elements")
    return coords


# ============================================================================
# ANNOTATION AND CLICKING METHODS
# ==========================================================================

def annotate_click_and_save(x, y, label_prefix, screenshot_path="screen.png"):
    """Annotate click location and save screenshot"""
    capture_screenshot(screenshot_path)
    img = cv2.imread(screenshot_path, cv2.IMREAD_COLOR)
    if img is None:
        return None
    ix, iy = int(x), int(y)
    cv2.circle(img, (ix, iy), 12, (0, 0, 255), 3)
    cv2.drawMarker(img, (ix, iy), (0, 0, 255), markerType=cv2.MARKER_TILTED_CROSS, markerSize=20, thickness=2)
    coord_text = f"{label_prefix} ({ix},{iy})"
    cv2.putText(img, coord_text, (max(5, ix + 14), max(25, iy - 14)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2, cv2.LINE_AA)
    ts = time.strftime("%Y%m%d_%H%M%S")
    out_name = f"{label_prefix}_click_{ts}_{ix}_{iy}.png"
    out_path = parent_dir_path(out_name)
    cv2.imwrite(out_path, img)
    return out_path


def click_with_annotation(x, y, label_prefix, screenshot_path="screen.png"):
    """Click at coordinates with annotation"""
    try:
        annotate_click_and_save(x, y, label_prefix, screenshot_path)
    except Exception:
        pass
    pyautogui.click(x, y)


def click_field_with_offset(field_coords, x_offset=100, y_offset=0, label_prefix="field_click", screenshot_path="screen.png"):
    """Click field with offset"""
    field_x, field_y = field_coords
    click_x = field_x + x_offset
    click_y = field_y + y_offset
    click_with_annotation(click_x, click_y, label_prefix, screenshot_path)
    return (click_x, click_y)


def find_and_click_text(target_text, words, label_prefix="text_click", screenshot_path="screen.png", x_offset=0, y_offset=0):
    """Find and click text with multiple strategies"""
    coords = find_text_with_multiple_strategies(target_text, words, f"Clicking '{target_text}'")
    if coords:
        click_x = coords[0] + x_offset
        click_y = coords[1] + y_offset
        click_with_annotation(click_x, click_y, label_prefix, screenshot_path)
        return True
    return False


def find_and_click_second_occurrence(target_text, words, label_prefix="second_click", screenshot_path="screen.png"):
    """Find and click second occurrence of text"""
    matches = []
    for w in words:
        if target_text in w.description:
            matches.append(get_center(w.bounding_poly.vertices))
    if len(matches) < 2:
        print(f"❌ Could not find 2nd occurrence of '{target_text}' (found {len(matches)})")
        return False
    click_x, click_y = matches[1]
    click_with_annotation(click_x, click_y, label_prefix, screenshot_path)
    print(f"✅ Clicked 2nd occurrence of '{target_text}'")
    return True


# ============================================================================
# TEMPLATE MATCHING METHODS
# ==========================================================================

def multiscale_template_match(screenshot, template, scales, threshold=0.6):
    """Perform multiscale template matching"""
    roi_gray = cv2.cvtColor(screenshot, cv2.COLOR_BGR2GRAY)
    tpl_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)
    roi_edges = cv2.Canny(roi_gray, 50, 150)
    tpl_edges = cv2.Canny(tpl_gray, 50, 150)

    best_score, best_loc, best_wh, best_source = -1.0, None, None, None
    for s in scales:
        resized_tpl = cv2.resize(tpl_gray, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        resized_edges = cv2.resize(tpl_edges, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        th, tw = resized_tpl.shape[:2]
        rh, rw = roi_gray.shape[:2]
        if th >= rh or tw >= rw:
            continue
        res_g = cv2.matchTemplate(roi_gray, resized_tpl, cv2.TM_CCOEFF_NORMED)
        _, max_val_g, _, max_loc_g = cv2.minMaxLoc(res_g)
        if max_val_g > best_score:
            best_score, best_loc, best_wh, best_source = max_val_g, max_loc_g, (tw, th), "gray"
        res_e = cv2.matchTemplate(roi_edges, resized_edges, cv2.TM_CCOEFF_NORMED)
        _, max_val_e, _, max_loc_e = cv2.minMaxLoc(res_e)
        if max_val_e > best_score:
            best_score, best_loc, best_wh, best_source = max_val_e, max_loc_e, (tw, th), "edge"
    return best_score, best_loc, best_wh, best_source


def find_and_click_template(screenshot_path, template_path, threshold=0.6, label_prefix="template"):
    """Find and click template in screenshot"""
    screenshot = cv2.imread(screenshot_path, cv2.IMREAD_COLOR)
    template = cv2.imread(template_path, cv2.IMREAD_COLOR)
    if screenshot is None or template is None:
        print("⚠️ Could not load screenshot or template.")
        return False
    scales = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5]
    best_score, best_loc, best_wh, best_source = multiscale_template_match(screenshot, template, scales)
    if best_score >= threshold and best_loc is not None:
        tw, th = best_wh
        cx = best_loc[0] + tw // 2
        cy = best_loc[1] + th // 2
        try:
            annotate_click_and_save(cx, cy, label_prefix)
        except Exception:
            pass
        pyautogui.click(cx, cy)
        print(f"✅ Clicked template '{template_path}' at ({cx},{cy}) score={best_score:.3f} method={best_source}")
        return True
    print(f"⚠️ Template not found: {template_path} (best score: {best_score:.3f})")
    return False


def find_and_click_template_with_offset(screenshot_path, template_path, threshold=0.6, window_offset=(0, 0), label_prefix="template_win"):
    """Find and click template with window offset"""
    screenshot = cv2.imread(screenshot_path, cv2.IMREAD_COLOR)
    template = cv2.imread(template_path, cv2.IMREAD_COLOR)
    if screenshot is None or template is None:
        print("⚠️ Could not load screenshot or template.")
        return False
    scales = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5]
    best_score, best_loc, best_wh, best_source = multiscale_template_match(screenshot, template, scales)
    if best_score >= threshold and best_loc is not None:
        tw, th = best_wh
        local_cx = best_loc[0] + tw // 2
        local_cy = best_loc[1] + th // 2
        cx = local_cx + window_offset[0]
        cy = local_cy + window_offset[1]
        try:
            annotate_click_and_save(cx, cy, label_prefix)
        except Exception:
            pass
        pyautogui.click(cx, cy)
        print(f"✅ Clicked template '{template_path}' in window at ({cx},{cy}) score={best_score:.3f} method={best_source}")
        return True
    print(f"⚠️ Template not found in window: {template_path} (best score: {best_score:.3f})")
    return False


def find_all_template_matches(screenshot_path, template_path, threshold=0.6, window_offset=(0, 0)):
    """Find all template matches in screenshot"""
    screenshot = cv2.imread(screenshot_path, cv2.IMREAD_COLOR)
    template = cv2.imread(template_path, cv2.IMREAD_COLOR)
    if screenshot is None or template is None:
        print("⚠️ Could not load screenshot or template.")
        return []
    def multiscale_match_all(roi_bgr, tpl_bgr, scales):
        roi_gray = cv2.cvtColor(roi_bgr, cv2.COLOR_BGR2GRAY)
        tpl_gray = cv2.cvtColor(tpl_bgr, cv2.COLOR_BGR2GRAY)
        roi_edges = cv2.Canny(roi_gray, 50, 150)
        tpl_edges = cv2.Canny(tpl_gray, 50, 150)
        all_matches = []
        for s in scales:
            resized_tpl = cv2.resize(tpl_gray, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
            resized_edges = cv2.resize(tpl_edges, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
            th, tw = resized_tpl.shape[:2]
            rh, rw = roi_gray.shape[:2]
            if th >= rh or tw >= rw:
                continue
            res_g = cv2.matchTemplate(roi_gray, resized_tpl, cv2.TM_CCOEFF_NORMED)
            res_e = cv2.matchTemplate(roi_edges, resized_edges, cv2.TM_CCOEFF_NORMED)
            locations_g = np.where(res_g >= threshold)
            for pt in zip(*locations_g[::-1]):
                score = res_g[pt[1], pt[0]]
                all_matches.append((pt[0], pt[1], tw, th, score, "gray", s))
            locations_e = np.where(res_e >= threshold)
            for pt in zip(*locations_e[::-1]):
                score = res_e[pt[1], pt[0]]
                all_matches.append((pt[0], pt[1], tw, th, score, "edge", s))
        return all_matches
    all_matches = multiscale_match_all(screenshot, template, [0.5, 0.65, 0.8, 1.0, 1.2, 1.4, 1.6])
    if not all_matches:
        return []
    filtered_matches = []
    for match in all_matches:
        x, y, w, h, score, method, scale = match
        is_duplicate = False
        for existing in filtered_matches:
            ex, ey, ew, eh, _, _, _ = existing
            if (abs(x - ex) < w/2 and abs(y - ey) < h/2):
                if score > existing[4]:
                    filtered_matches.remove(existing)
                    filtered_matches.append(match)
                is_duplicate = True
                break
        if not is_duplicate:
            filtered_matches.append(match)
    filtered_matches.sort(key=lambda x: x[4], reverse=True)
    return filtered_matches


def find_and_click_template_by_index(screenshot_path, template_path, threshold=0.6, target_index=0, window_offset=(0, 0), label_prefix="template"):
    """Find all template matches and click on the one at target_index"""
    all_matches = find_all_template_matches(screenshot_path, template_path, threshold, window_offset)
    if not all_matches:
        print("⚠️ No template matches found.")
        return False
    print(f"🔍 Found {len(all_matches)} template matches:")
    for i, match in enumerate(all_matches):
        x, y, w, h, score, method, scale = match
        screen_x = x + window_offset[0]
        screen_y = y + window_offset[1]
        cx = screen_x + w // 2
        cy = screen_y + h // 2
        print(f"  {i}: ({cx},{cy}) score={score:.3f} method={method} scale={scale:.2f}")
    if target_index >= len(all_matches):
        print(f"⚠️ Target index {target_index} is out of range. Found only {len(all_matches)} matches.")
        return False
    target_match = all_matches[target_index]
    x, y, w, h, score, method, scale = target_match
    screen_x = x + window_offset[0]
    screen_y = y + window_offset[1]
    cx = screen_x + w // 2
    cy = screen_y + h // 2
    try:
        annotate_click_and_save(cx, cy, f"{label_prefix}_{target_index}")
    except Exception:
        pass
    pyautogui.click(cx, cy)
    print(f"✅ Clicked template #{target_index} ({method}) at ({cx},{cy}) score={score:.3f}")
    return True


# ============================================================================
# SELENIUM METHODS (DIRECT)
# ============================================================================

def setup_chrome_driver(download_dir=None, headless=False):
    """Setup Chrome driver with download configuration"""
    if download_dir is None:
        download_dir = os.path.join(tempfile.gettempdir(), "ocr_auto_downloads")
    try:
        os.makedirs(download_dir, exist_ok=True)
    except Exception:
        pass
    chrome_options = Options()
    chrome_prefs = {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "profile.default_content_setting_values.automatic_downloads": 1,
    }
    chrome_options.add_experimental_option("prefs", chrome_prefs)
    chrome_options.add_argument("--disable-features=DownloadBubble,DownloadBubbleV2")
    chrome_options.add_argument("--safebrowsing-disable-download-protection")
    chrome_options.add_argument("--safebrowsing-disable-extension-blacklist")
    chrome_options.add_argument("--no-default-browser-check")
    chrome_options.add_argument("--no-first-run")
    if headless:
        chrome_options.add_argument("--headless")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    try:
        driver.execute_cdp_cmd("Page.setDownloadBehavior", {
            "behavior": "allow",
            "downloadPath": download_dir
        })
    except Exception:
        pass
    driver.maximize_window()
    time.sleep(1.5)
    return driver, download_dir


def login_to_oracle_app(driver, username="Operations", password="login1234", 
                       url="http://devasa-oraeb001.nagarro.local:8000/OA_HTML/OA.jsp?page=/oracle/apps/fnd/framework/navigate/webui/NewHomePG&homePage=Y&OAPB=FWK_HOMEPAGE_BRAND&transactionid=1684082174&oapc=2&oas=ISGuBJjs2u-tnBOP5R7WEw..#dummyAnchor"):
    """Login to Oracle application"""
    try:
        driver.get(url)
        time.sleep(1)
        driver.find_element(By.XPATH, "//input[@id='usernameField']").send_keys(username)
        driver.find_element(By.XPATH, "//input[@id='passwordField']").send_keys(password)
        driver.find_element(By.XPATH, "//button[normalize-space()='Log In']").click()
        time.sleep(3)
        return True
    except Exception as e:
        print(f"⚠️ Login failed: {e}")
        return False


def navigate_to_module(driver, module_path):
    """Navigate to specific module in Oracle app"""
    try:
        for module in module_path:
            driver.find_element(By.XPATH, f"//div[normalize-space()='{module}']").click()
            time.sleep(1.5)
        return True
    except Exception as e:
        print(f"⚠️ Navigation failed: {e}")
        return False


def wait_for_download_and_open(download_dir, timeout=90):
    """Wait for file download and open it"""
    deadline = time.time() + timeout
    downloaded_file = None
    while time.time() < deadline:
        time.sleep(1)
        done = [p for p in glob.glob(os.path.join(download_dir, "*")) if not p.endswith(".crdownload")]
        if done:
            downloaded_file = max(done, key=os.path.getmtime)
            break
    if downloaded_file and os.path.isfile(downloaded_file):
        try:
            os.startfile(downloaded_file)
            time.sleep(2)
            return downloaded_file
        except Exception:
            pass
    return None


# ============================================================================
# KEY FLOW EXECUTION HELPERS (CSV-FREE)
# ============================================================================

def execute_ocr_flow_step(step_number, label_text, value_text=None, screenshot_path="screen.png", 
                         x_offset=100, y_offset=0, retry_count=2):
    """Execute a single OCR step: find label, click with offset, optionally type value."""
    print(f"🔍 Step {step_number}: Looking for '{label_text}'")
    for attempt in range(retry_count + 1):
        try:
            capture_screenshot(screenshot_path)
            texts = detect_text(screenshot_path)
            if not texts:
                print(f"❌ Step {step_number}: OCR returned no text (attempt {attempt + 1})")
                if attempt < retry_count:
                    time.sleep(2)
                    continue
                return False
            words = [t for t in texts[1:] if t.description and t.description.strip()]
            coords = find_text_with_multiple_strategies(label_text, words, f"Step {step_number}")
            if coords:
                click_x = coords[0] + x_offset
                click_y = coords[1] + y_offset
                click_with_annotation(click_x, click_y, f"step{step_number}_click", screenshot_path)
                if value_text:
                    time.sleep(0.3)
                    pyautogui.typewrite(value_text, interval=0.05)
                    print(f"✅ Step {step_number}: Set '{label_text}' -> '{value_text}'")
                else:
                    print(f"✅ Step {step_number}: Clicked on '{label_text}'")
                return True
            else:
                if attempt < retry_count:
                    print(f"⚠️ Step {step_number}: Retrying in 2 seconds...")
                    time.sleep(2)
                    continue
                else:
                    print(f"❌ Step {step_number}: Could not find '{label_text}' after {retry_count + 1} attempts")
                    return False
        except Exception as e:
            print(f"⚠️ Step {step_number}: Error - {e}")
            if attempt < retry_count:
                time.sleep(2)
                continue
            return False
    return False


def execute_keyboard_action(action, delay=0.5):
    """Press a keyboard key with an optional delay."""
    try:
        if action.lower() == 'enter':
            pyautogui.press('enter')
        elif action.lower() == 'tab':
            pyautogui.press('tab')
        elif action.lower() == 'escape':
            pyautogui.press('escape')
        else:
            pyautogui.press(action)
        time.sleep(delay)
        print(f"✅ Pressed {action.upper()}")
        return True
    except Exception as e:
        print(f"⚠️ Keyboard action failed: {e}")
        return False


def execute_type_text(text, interval=0.05, delay=0.3):
    """Type text with specified interval and delay."""
    try:
        time.sleep(delay)
        pyautogui.typewrite(text, interval=interval)
        print(f"✅ Typed: '{text}'")
        return True
    except Exception as e:
        print(f"⚠️ Typing failed: {e}")
        return False


# ============================================================================
# PARAMETERIZED FLOW HELPERS (NO CSV)
# ==========================================================================

def ocr_click_label(label_text: str, screenshot_path: str = "screen.png", retry_count: int = 2) -> bool:
    """Click the label/text on screen using OCR."""
    return execute_ocr_flow_step(0, label_text, None, screenshot_path, x_offset=0, y_offset=0, retry_count=retry_count)


def ocr_click_right_and_type(label_text: str, value_text: str, x_offset: int = 70, screenshot_path: str = "screen.png", retry_count: int = 2) -> bool:
    """Find label, click right by x_offset, and type the value."""
    print(f"🔧 Action: Click right of '{label_text}' by {x_offset}px and type value")
    return execute_ocr_flow_step(0, label_text, value_text, screenshot_path, x_offset=x_offset, y_offset=0, retry_count=retry_count)


def ocr_find_and_click_second(label_text: str, screenshot_path: str = "screen.png") -> bool:
    """Find all occurrences of label; click second if available."""
    capture_screenshot(screenshot_path)
    texts = detect_text(screenshot_path)
    if not texts:
        return False
    words = [t for t in texts[1:] if t.description and t.description.strip()]
    matches = []
    for w in words:
        if label_text in (w.description or ""):
            matches.append(get_center(w.bounding_poly.vertices))
    if len(matches) < 2:
        print(f"❌ Could not find 2nd occurrence of '{label_text}'")
        return False
    cx, cy = matches[1]
    click_with_annotation(cx, cy, f"click_second_{label_text}", screenshot_path)
    return True


def click_template(template_path: str, threshold: float = 0.6, label_prefix: str = "template", window_offset=(0, 0)) -> bool:
    """Click a UI element using template matching, supports window offset."""
    if window_offset != (0, 0):
        window_screenshot_path = "window_screenshot.png"
        capture_focused_window_screenshot(window_screenshot_path)
        return find_and_click_template_with_offset(window_screenshot_path, template_path, threshold, window_offset, label_prefix)
    capture_screenshot("screen.png")
    return find_and_click_template("screen.png", template_path, threshold, label_prefix)


def type_text(value: str, interval: float = 0.05, delay: float = 0.3) -> bool:
    """Type arbitrary text with timing controls."""
    return execute_type_text(value, interval=interval, delay=delay)


def press_key(key: str, delay: float = 0.5) -> bool:
    """Press a keyboard key with delay."""
    return execute_keyboard_action(key, delay=delay)


# ============================================================================
# EXAMPLE USAGE (NO CSV)
# ==========================================================================

def example_usage_direct():
    clean_screenshots_dir()
    # Example: Click Find and type a name 70px to the right
    ocr_click_right_and_type("Find", "Discount SuperStore", x_offset=70)


if __name__ == "__main__":
    example_usage_direct()
