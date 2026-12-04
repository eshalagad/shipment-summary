# Shipment Summary

This project runs a Python shipment summary in a web browser. It reads `orders.csv`, calculates shipped revenue for each warehouse, counts pending and cancelled orders, and displays the results. You can also download the generated `summary.txt` file.

## How to open the page

Open the published GitHub Pages link in a web browser. The page loads Python with Pyodide and reads `shipment_summary.py` and `orders.csv` from the same folder.

For local testing, serve the project folder with a local web server rather than opening the HTML file directly. For example, run `python -m http.server` in the project folder, then open `http://localhost:8000`.

## How to change the order data

Open `orders.csv` in a text editor or spreadsheet program. Keep the header row and these columns:

`order_id,warehouse,item,quantity,unit_price,status`

Add, remove, or edit order rows. Use `Shipped`, `Pending`, or `Cancelled` for the status. Save the file, refresh the page, and run the summary again.
