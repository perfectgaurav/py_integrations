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
	ocr_click_right_and_type,
	click_template,
	type_text,
	execute_keyboard_action,
	capture_focused_window_screenshot,
	find_and_click_template_with_offset,
	find_and_click_template
)

SCREENSHOT_PATH = "screen.png"
reference_path = os.path.join(Path(__file__).resolve().parent.parent, "Reference")

def test_download_and_book_order():
	order_name = "Discount SuperStore"
	driver, download_dir = setup_chrome_driver()
	try:
		assert login_to_oracle_app(driver), "Login failed"
		assert navigate_to_module(driver, [
			"Order Management Super User, Vision Operations (USA)",
			"Orders, Returns",
			"Sales Orders"
		]), "Navigation to Sales Orders failed"
		file_path = wait_for_download_and_open(download_dir, timeout=90)
		assert file_path, "Downloaded Sales Orders file not found"
	except Exception as e:
		driver.quit()
		raise e

	# After opening the downloaded file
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
		assert False, "Checkbox not found after multiple attempts"

	capture_screenshot(SCREENSHOT_PATH)
	if not find_and_click_template(SCREENSHOT_PATH, f"{reference_path}//ellipses.png", threshold=0.6, label_prefix="ellipses"):
		time.sleep(1.0)
		capture_screenshot(SCREENSHOT_PATH)
		assert find_and_click_template(SCREENSHOT_PATH, f"{reference_path}//ellipses.png", threshold=0.5, label_prefix="ellipses_retry"), "Could not find ellipses icon"

	capture_screenshot(SCREENSHOT_PATH)
	texts = detect_text(SCREENSHOT_PATH)
	assert texts, "OCR returned no text when searching for 'Find'"
	words = [t for t in texts[1:] if t.description and t.description.strip()]
	coords = find_text_with_multiple_strategies("Find", words, "Find field")
	assert coords, "Could not find 'Find' field"
	cx, cy = coords
	annotate_click_and_save(cx + 70, cy, "click_find_right")
	from pyautogui import click
	click(cx + 70, cy)
	type_text(order_name, interval=0.05, delay=0.2)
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
		execute_keyboard_action('enter', delay=1.0)

	# Click Book Order button
	capture_screenshot(SCREENSHOT_PATH)
	texts = detect_text(SCREENSHOT_PATH)
	words = [t for t in texts[1:] if t.description and t.description.strip()] if texts else []
	coords_book = find_text_with_multiple_strategies("Book Order", words, "Click Book Order")
	assert coords_book, "Book Order button not found"
	bx, by = coords_book
	annotate_click_and_save(bx, by, "click_book_order")
	click(bx, by)

	# Click final OK button
	time.sleep(1.0)
	capture_screenshot(SCREENSHOT_PATH)
	texts = detect_text(SCREENSHOT_PATH)
	words = [t for t in texts[1:] if t.description and t.description.strip()] if texts else []
	coords_final_ok = find_text_with_multiple_strategies("OK", words, "Click final OK")
	assert coords_final_ok, "Final OK button not found"
	fokx, foky = coords_final_ok
	annotate_click_and_save(fokx, foky, "click_final_ok")
	click(fokx, foky)

	# Verify order creation
	# This step depends on application feedback, here we assume a success message appears
	# We capture screenshot and check for 'Discount SuperStore' text
	time.sleep(2.0)
	capture_screenshot(SCREENSHOT_PATH)
	texts = detect_text(SCREENSHOT_PATH)
	found_order = any(order_name in (t.description or "") for t in texts) if texts else False
	assert found_order, f"Order named '{order_name}' was not successfully created"

	try:
		driver.quit()
	except Exception:
		pass


if __name__ == '__main__':
	test_download_and_book_order()