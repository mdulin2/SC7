#!/usr/bin/env python3
import csv
import json
import datetime
from collections import defaultdict

def parse_row(r):
	# normalize and parse common fields; keep originals if parsing fails
	def to_int(x):
		try:
			return int(str(x).strip())
		except Exception:
			return None

	def to_float(x):
		if x is None:
			return None
		s = str(x).strip()
		if s == '':
			return None
		# handle parentheses for negative values like ($1,353)
		negative = False
		if s.startswith('(') and s.endswith(')'):
			negative = True
			s = s[1:-1].strip()
		# remove dollar sign, commas and spaces
		s = s.replace('$', '').replace(',', '').replace(' ', '')
		try:
			val = float(s)
			return -val if negative else val
		except Exception:
			return None

	def to_bool(x):
		return str(x).strip() in ('1','True','true','TRUE','yes','Yes')

	return {
		'purchase_id': to_int(r.get('purchase_id') or r.get('id') or ''),
		'timestamp': r.get('timestamp', '').strip(),
		'parsed_timestamp': parse_ts(r.get('timestamp', '').strip()),
		'company': r.get('company', '').strip(),
		'amount': to_float(r.get('amount', '')),
		'location': r.get('location', '').strip(),
		'is_fraud': to_bool(r.get('is_fraud', '0')),
		'associated_mcd_location': r.get('associated_mcd_location', '').strip(),
		'raw': dict(r)  # keep raw row for any extra fields
	}

def parse_ts(s):
	"""Parse an ISO-like timestamp, tolerate trailing Z."""
	if not s:
		return None
	s = s.strip()
	if s.endswith('Z'):
		s = s[:-1]
	try:
		# datetime.fromisoformat handles "YYYY-MM-DDTHH:MM:SS[.ffffff]"
		return datetime.datetime.fromisoformat(s)
	except Exception:
		# best-effort fallback
		for fmt in ("%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S"):
			try:
				return datetime.datetime.strptime(s, fmt)
			except Exception:
				continue
		return None

def load_and_group(csv_path):
	grouped = defaultdict(list)
	with open(csv_path, newline='', encoding='utf-8') as f:
		reader = csv.DictReader(f)
		for row in reader:
			card = (row.get('card_number') or row.get('card') or '').strip()
			if not card:
				# skip rows without a card identifier
				continue
			tx = parse_row(row)
			grouped[card].append(tx)

	# sort each card's transactions by parsed_timestamp (new). None timestamps go last.
	for card, txs in grouped.items():
		grouped[card] = sorted(txs, key=lambda t: (t.get('parsed_timestamp') is None, t.get('parsed_timestamp')))
	return dict(grouped)


def main():
	data = load_and_group('purchases.csv')
	counter = 0 

	location_list = {}
	city_list = {}
	purchase_before_fraud = {}
	for card in data:
		card_no = card 
		card_data = data[card]

		index = 0
		found_fraud = False
		for tx in card_data:
			#print(tx)
			if tx['is_fraud']:
				found_fraud = True
				break
			index += 1

		before_fraud = card_data[:index+1]
		if not found_fraud:
			continue 

		if index > 0:
			purchase = card_data[index-1]
			key = (purchase['company'], purchase['location'])

			if key not in purchase_before_fraud:
				purchase_before_fraud[key] = 0 

			purchase_before_fraud[key] += 1

		for tx in before_fraud:
			counter += 1
			loc = tx['location']
			key = (tx['company'], loc)
			if key not in location_list:
				location_list[key] = 0
			location_list[key] += 1

			if loc not in city_list:
				city_list[loc] = 0
			city_list[loc] += 1

	print("Frequent Cities for Fraudulent Transactions:")
	for city, count in city_list.items():
		print(f"City: {city}, Count: {count}")

	# print(f"Card: {card_no}, Total Fraudulent Transactions: {counter}")
	# print(f"Loaded data for {len(data)} unique cards.")
	# print("Previous Purchases Before Fraudulent Transactions:")
	# for card, purchases in purchase_before_fraud.items():
	# 	print(f"Card: {card}, Previous Purchases: {purchases}")

	print("McDonald's associated locations for fraudulent transactions:", purchase_before_fraud[("McDonald's", "Yakima")])

	print("Total Fraudulent Transactions:", counter)
	print("Frequent Locations for Fraudulent Transactions:")	
	for (company, location), count in location_list.items():
		if(count > 1):
			print(f"Company: {company}, Location: {location}, Count: {count}")
if __name__ == '__main__':
	main()
