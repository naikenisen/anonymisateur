import random
import string


def generate_code(idx):
	# Format: 001-XYZ (XYZ = random 3 chars, no 'O' or '0')
	chars = ''.join([c for c in string.ascii_uppercase + string.digits if c not in ['O', '0']])
	prefix = str(idx + 1).zfill(3)
	suffix = ''.join(random.choices(chars, k=3))
	return f"{prefix}-{suffix}"


def main():
	try:
		n = int(input("Combien de codes voulez-vous générer ? (1-1000): "))
		if not (1 <= n <= 1000):
			print("Veuillez entrer un nombre entre 1 et 1000.")
			return
	except Exception:
		print("Entrée invalide.")
		return

	codes = set()
	idx = 0
	while len(codes) < n:
		code = generate_code(idx)
		if code not in codes:
			codes.add(code)
		idx += 1

	codes_list = list(codes)
	codes_list.sort()
	print("\n".join(codes_list))
	print(f"\n{n} codes générés !")


if __name__ == "__main__":
	main()