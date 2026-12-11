# Cupcake Bakery

A responsive bakery ordering prototype with an English, Russian, and Uzbek interface. Product prices are in Uzbek so‘m, and each basket line calculates **unit price × quantity**.

## Run with Python

Install Python 3, then run `python app.py` from this folder. The Python standard-library server opens the app at `http://127.0.0.1:8000` and saves the demo state to `data.json`. No packages are needed.

You can also open `index.html` directly. In that mode, the app uses browser storage instead of the Python API.

## Customer features

- Browse bakery boxes, croissants, cookies, bread, snacks, cold drinks, and coffee.
- Search and filter the catalog; change item quantities and see line totals, discounts, and the basket total update.
- Apply the demo code `SWEET10` for 10% off baskets of 100,000 UZS or more.
- Choose pickup at the Mustaqillik counter or Chorsu stall, today or tomorrow, and a pickup time.
- Save a local profile, view order history, add a pickup note, and copy the order summary.
- Read bakery details and help, view a location card, and try the demo chat.

## Admin demo

Open **Settings → Admin panel** to view today's sales and revenue, pickup-time counts, delays, cancellations, incident notes, product stock, and bake-time reminders. You can mark an order delayed or cancelled and edit sample stock.

## Important

This is a classroom demo. Profile, chat, orders, and admin data are saved locally in `data.json` when using Python, or in the current browser when opening the HTML directly. There is no real registration, shared database, staff chat, payment, or order submission. Admin mode has no authentication and is for demonstration only. Prices and inventory are sample data. Phone numbers accept digits only.

### Example order

Add one Standard set and raise its quantity to three: **30,000 × 3 = 90,000 UZS**. Enter `Ali`, choose the Chorsu stall, tomorrow, and 12:00–14:00, then confirm. The pickup preview shows the name, time, three sets, and total.

## Photo credits

Catalog photos for cookies, lemonade, and cappuccino are local copies of Unsplash photographs: [cookies](https://unsplash.com/photos/a-group-of-brown-round-objects-4_iY1XhCciM), [lemonade](https://unsplash.com/photos/clear-drinking-glass-with-yellow-liquid-n2UIhedScXo), and [cappuccino](https://unsplash.com/photos/a-cappuccino-on-a-saucer-with-a-spoon-eUZUX2-v0uM). The bakery-box photos were supplied with the project brief.
