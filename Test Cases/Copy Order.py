import time
import sys
import os
from pathlib import Path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Utils.MethodsDirect import (
	setup_chrome_driver,
	login_to_oracle_app,
	navigate_to_module,
	wait_for_download_and_open,
	capture_screenshot,
	detect_text,
	find_text_with_multiple_strategies,
	annotate_click_and_save,
	execute_keyboard_action,
	capture_focused_window_screenshot,
	find_and_click_template_with_offset,
	find_and_click_template,
	type_text
)

SCREENSHOT_PATH = "screen.png"
reference_path = os.path.join(Path(__file__).resolve().parent.parent, "Reference")


def run():
	order_number = "69406"
	
	driver, download_dir = setup_chrome_driver()
	try:
		if not login_to_oracle_app(driver):
			return
		if not navigate_to_module(driver, [
			"Order Management Super User, Vision Operations (USA)",
			"Orders, Returns",
			"Order Organizer"
		]):
			return
		_ = wait_for_download_and_open(download_dir, timeout=90)
	finally:
		try:
			driver.quit()
		except Exception:
			pass

	time.sleep(2.0)
	capture_screenshot(SCREENSHOT_PATH)
	checkbox_clicked = False
	window_screenshot_path = "window_screenshot.png"
	thresholds = [0.8, 0.7, 0.6, 0.5]
	try:
		import win32gui
		wx1, wy1, wx2, wy2 = win32gui.GetWindowRect(win32gui.GetForegroundWindow())
		window_offset = (wx1, wy1)
	except Exception:
		window_offset = (0, 0)
	for t in thresholds:
		capture_focused_window_screenshot(window_screenshot_path)
		if find_and_click_template_with_offset(window_screenshot_path, f'{reference_path}//Checkbox.png', threshold=t, window_offset=window_offset):
			checkbox_clicked = True
			break
		time.sleep(0.5)
	if checkbox_clicked:
		time.sleep(0.5)
		execute_keyboard_action('tab', delay=0.5)
		execute_keyboard_action('enter', delay=0.5)
		time.sleep(10.0)
	else:
		print("❌ Checkbox not found after multiple attempts")

	capture_screenshot(SCREENSHOT_PATH)
	if not find_and_click_template(SCREENSHOT_PATH, f"{reference_path}//ellipses.png", threshold=0.6, label_prefix="ellipses"):
		time.sleep(1.0)
		capture_screenshot(SCREENSHOT_PATH)
		if not find_and_click_template(SCREENSHOT_PATH, f"{reference_path}//ellipses.png", threshold=0.5, label_prefix="ellipses_retry"):
			print("❌ Could not find ellipses icon")
			return

	capture_screenshot(SCREENSHOT_PATH)
	texts = detect_text(SCREENSHOT_PATH)
	if not texts:
		print("❌ OCR returned no text when searching for 'Find'")
		return
	words = [t for t in texts[1:] if t.description and t.description.strip()]
	coords = find_text_with_multiple_strategies("Find", words, "Find field")
	if not coords:
		print("❌ Could not find 'Find' field")
		return
	cx, cy = coords
	annotate_click_and_save(cx + 70, cy, "click_find_right")
	from pyautogui import click
	click(cx + 70, cy)
	type_text(order_number, interval=0.05, delay=0.2)
	execute_keyboard_action('enter', delay=0.5)

	time.sleep(1.0)
	capture_screenshot(SCREENSHOT_PATH)
	texts = detect_text(SCREENSHOT_PATH)
	words = [t for t in texts[1:] if t.description and t.description.strip()] if texts else []
	coords_ok = find_text_with_multiple_strategies("OK", words, "Click OK")
	if coords_ok:
		okx, oky = coords_ok
		annotate_click_and_save(okx, oky, "click_ok")
		click(okx, oky)
	else:
		print("⚠️ OK button not found; pressing ENTER as fallback")
		execute_keyboard_action('enter', delay=1.0)

	time.sleep(1.0)
	capture_screenshot(SCREENSHOT_PATH)
	texts = detect_text(SCREENSHOT_PATH)
	words = [t for t in texts[1:] if t.description and t.description.strip()] if texts else []
	coords_actions = find_text_with_multiple_strategies("Actions", words, "Click Actions")
	if coords_actions:
		actions_x, actions_y = coords_actions
		annotate_click_and_save(actions_x, actions_y, "click_actions")
		click(actions_x, actions_y)
	else:
		print("❌ Actions button not found")
		return

	time.sleep(1.0)
	capture_screenshot(SCREENSHOT_PATH)
	texts = detect_text(SCREENSHOT_PATH)
	words = [t for t in texts[1:] if t.description and t.description.strip()] if texts else []
	coords_copy = find_text_with_multiple_strategies("Copy", words, "Click Copy")
	if coords_copy:
		copy_x, copy_y = coords_copy
		annotate_click_and_save(copy_x, copy_y, "click_copy")
		click(copy_x, copy_y)
	else:
		print("❌ Copy button not found")
		return

	time.sleep(3.0)
	capture_screenshot(SCREENSHOT_PATH)
	texts = detect_text(SCREENSHOT_PATH)
	words = [t for t in texts[1:] if t.description and t.description.strip()] if texts else []
	coords_ok1 = find_text_with_multiple_strategies("OK", words, "Click OK first")
	if coords_ok1:
		ok1x, ok1y = coords_ok1
		annotate_click_and_save(ok1x, ok1y, "click_ok1")
		click(ok1x, ok1y)
	else:
		print("❌ First OK button not found")
		return

	time.sleep(4.0)
	capture_screenshot(SCREENSHOT_PATH)
	texts = detect_text(SCREENSHOT_PATH)
	words = [t for t in texts[1:] if t.description and t.description.strip()] if texts else []
	coords_ok2 = find_text_with_multiple_strategies("OK", words, "Click OK second")
	if coords_ok2:
		ok2x, ok2y = coords_ok2
		annotate_click_and_save(ok2x, ok2y, "click_ok2")
		click(ok2x, ok2y)
	else:
		print("❌ Second OK button not found")
		return

	time.sleep(2.0)
	capture_screenshot(SCREENSHOT_PATH)
	texts = detect_text(SCREENSHOT_PATH)
	words = [t for t in texts[1:] if t.description and t.description.strip()] if texts else []
	coords_continue = find_text_with_multiple_strategies("Continue", words, "Click Continue")
	if coords_continue:
		cont_x, cont_y = coords_continue
		annotate_click_and_save(cont_x, cont_y, "click_continue")
		click(cont_x, cont_y)
	else:
		print("❌ Continue button not found")
		return

	time.sleep(1.0)
	capture_screenshot(SCREENSHOT_PATH)
	texts = detect_text(SCREENSHOT_PATH)
	words = [t for t in texts[1:] if t.description and t.description.strip()] if texts else []
	coords_open = find_text_with_multiple_strategies("Open", words, "Click Open")
	if coords_open:
		open_x, open_y = coords_open
		annotate_click_and_save(open_x, open_y, "click_open")
		click(open_x, open_y)
	else:
		print("❌ Open button not found")
		return

if __name__ == "__main__":
    run()