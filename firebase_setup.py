import os
import firebase_admin
from firebase_admin import credentials, firestore

def initialize_firebase():
	"""Initialize Firebase client.

	Behavior:
	- If the environment variable FIREBASE_CRED_PATH is set and points to an existing file, use it.
	- Else, look for a local file named `firebase_credentials.json` in the project folder.
	- If neither is found, raise FileNotFoundError with instructions.

	This avoids hard-coding credential paths in source control. Make sure you add
	your real JSON to `.gitignore` (see project `.gitignore`).
	"""
	# 1) environment variable (recommended)
	cred_path = os.getenv("FIREBASE_CRED_PATH")
	if cred_path:
		cred_path = os.path.expanduser(cred_path)
		if os.path.exists(cred_path):
			cred = credentials.Certificate(cred_path)
			firebase_admin.initialize_app(cred)
			return firestore.client()

	# 2) local project file (convenient for development)
	local_path = os.path.join(os.path.dirname(__file__), "firebase_credentials.json")
	if os.path.exists(local_path):
		cred = credentials.Certificate(local_path)
		firebase_admin.initialize_app(cred)
		return firestore.client()

	# Not found — provide an actionable error
	raise FileNotFoundError(
		"Firebase credentials not found. Set FIREBASE_CRED_PATH env var or place your credentials at\n"
		"`firebase_credentials.json` in the project folder. Do NOT commit the JSON file to git; add it to .gitignore."
	)
