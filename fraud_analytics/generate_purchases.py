#!/usr/bin/env python3
import csv
import random
import argparse
import datetime
import itertools

def luhn_checksum(number: str) -> int:
	total = 0
	rev = number[::-1]
	for i, ch in enumerate(rev):
		d = int(ch)
		if i % 2 == 0:
			total += d
		else:
			d *= 2
			if d > 9:
				d -= 9
			total += d
	return total % 10

def make_luhn_number(prefix: str, length: int = 16) -> str:
	payload = prefix + ''.join(str(random.randint(0,9)) for _ in range(length - len(prefix) - 1))
	for check in range(10):
		candidate = payload + str(check)
		if luhn_checksum(candidate) == 0:
			return candidate
	# fallback (shouldn't happen)
	return payload + '0'

def read_companies(csvpath):
	companies = []
	with open(csvpath, newline='', encoding='utf-8') as f:
		reader = csv.DictReader(f)
		for r in reader:
			name = r.get('Company') or r.get('company') or r.get('Company ')
			state = (r.get('State') or r.get('state') or '').strip()
			if name:
				companies.append({'name': name.strip(), 'state': state})
	return companies

def find_mcdonalds_location(companies):
	return "Yakima"  # default fallback city

def random_city():
	# All generated cities should be in Washington state.
	cities = ["Seattle","Spokane","Tacoma","Vancouver","Bellevue","Olympia","Bellingham","Yakima","Kirkland","Redmond","Renton","Kennewick","Pasco","Richland","Auburn","Federal Way","Everett","Wenatchee","Issaquah"]
	return random.choice(cities)

def random_timestamp(start_days_ago=365):
	now = datetime.datetime.utcnow()
	delta = datetime.timedelta(seconds=random.randint(0, start_days_ago*24*3600))
	ts = now - delta
	return ts.isoformat() + "Z"

def generate_purchases(companies, count=10000, fraud_card_ratio=0.02, seed=None, output="purchases.csv"):
	if seed is not None:
		random.seed(seed)
	# Build card pool
	card_pool_size = max(1000, count // 10)
	card_prefixes = ['4','5','34','37']  # Visa/Master/Amex-ish prefixes (Amex shorter but we will produce 16 digits)
	cards = []
	for _ in range(card_pool_size):
		prefix = random.choice(card_prefixes)
		card = make_luhn_number(prefix, 16)
		cards.append(card)
		
	# Mark some cards as fraud cards
	num_fraud_cards = max(1, int(card_pool_size * fraud_card_ratio))
	fraud_cards = set(random.sample(cards, num_fraud_cards))
	
	# Single McDonald's city used for all fraud associations
	mcd_city = find_mcdonalds_location(companies)

	# per-card state: whether the card has ever visited a McDonald's
	has_visited_mcd = {c: False for c in cards}

	# tuning probabilities
	mcd_visit_prob = 0.30              # chance a fraud-card transaction is a McD visit (non-fraud)
	fraud_prob = 0.01                   # chance a transaction is fraudulent AFTER a McD visit has occurred
	after_mc_visit_fraud_prob = 0.1  # additional fraud chance after McD visit

	# Prepare output
	headers = ['purchase_id','timestamp','card_number','company','amount','location','is_fraud']
	timestamp_start = datetime.datetime.utcnow() - datetime.timedelta(seconds=365*24*3600)
	with open(output, 'w', newline='', encoding='utf-8') as out_f:
		writer = csv.writer(out_f)
		writer.writerow(headers)

		for pid in range(1, count+1):
			card = random.choice(cards)
			merchant = random.choice(companies)
			# simulate amount (more smaller, fewer big)
			amount = round(random.expovariate(1/50) + 1, 2)

			is_fraud = False
			# If this card is a fraud card, it might be a McD visit
			if card in fraud_cards and random.random() < mcd_visit_prob and not has_visited_mcd.get(card, False):
				# Emit a McDonald's visit transaction (location is the city)
				location = mcd_city
				is_fraud = False
				merchant = {'name': "McDonald's"}
				has_visited_mcd[card] = True
				print(f"Card {card} (fraud) visited McD in {mcd_city}")
			else:
				# Default non-McD location (always WA city)
				city = random_city()
				# If this card is a fraud card that has previously visited a McD, this transaction might be fraud.

				if card in fraud_cards and has_visited_mcd.get(card, True) and random.random() < after_mc_visit_fraud_prob:
					is_fraud = True
					location = mcd_city
					amount = round(amount * random.uniform(1.5, 3.0), 2)  # fraud amounts tend to be higher
					print(f"Card {card} (fraud) transaction occurred in McD city {mcd_city}")

				# Add a few random frauds not associated with McD visits. Add some noise.
				elif card in fraud_cards and has_visited_mcd.get(card, False) and random.random() < fraud_prob:
					is_fraud = True
				else:
					# normal non-fraud purchase
					location = city
					is_fraud = False


			# Random time between previous and now. Maximum increase of an hour.
			timestamp_start += datetime.timedelta(seconds=random.randint(0, 3600))
			writer.writerow([pid, timestamp_start.isoformat() + "Z", card, merchant['name'], f"{amount:.2f}", location, "1" if is_fraud else "0"])
	print(f"Wrote {count} purchases to {output}. Fraud cards: {len(fraud_cards)}; McD city used for fraud association: {mcd_city}")


def parse_args():
	p = argparse.ArgumentParser(description="Generate synthetic credit-card purchases against Fortune 500 companies.")
	p.add_argument('--count', '-n', type=int, default=10000, help='Number of purchases to generate')
	p.add_argument('--output', '-o', default='purchases.csv', help='Output CSV file')
	p.add_argument('--csv', default='Fortune_500.csv', help='Path to Fortune_500.csv (relative to this script)')
	p.add_argument('--fraud-card-ratio', type=float, default=0.05, help='Fraction of cards that are fraud cards')
	p.add_argument('--seed', type=int, default=None, help='Random seed (optional)')
	return p.parse_args()

def main():
	args = parse_args()
	companies = read_companies(args.csv)
	if not companies:
		print("No companies parsed from", args.csv)
		return
	generate_purchases(companies, count=args.count, fraud_card_ratio=args.fraud_card_ratio, seed=args.seed, output=args.output)

if __name__ == '__main__':
	main()