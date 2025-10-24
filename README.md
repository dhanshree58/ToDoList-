# ToDoList App

A desktop task management application built with Kivy and Firebase, supporting both online (Firebase) and offline (local JSON) storage modes.

## Features

- Create, view, and manage tasks
- Cloud sync with Firebase Firestore
- Offline mode with local storage
- Date and time tracking
- Clean, modern UI with Kivy

# Setup Instructions

 1.Prerequisites

- Python 3+
- Kivy
- Firebase Admin SDK

```powershell
pip install kivy firebase-admin

 2. Firebase Credentials Setup (Required for Cloud Mode)
The app requires Firebase credentials to sync with the cloud.

Setup
- Obtain the Firebase service account JSON from the Firebase console.
- Either set the environment variable `FIREBASE_CRED_PATH` to the absolute path of the JSON file, or copy the JSON to the project root and name it `firebase_credentials.json` (not recommended for shared repos).

PowerShell example (temporary for current session):

```
$Env:FIREBASE_CRED_PATH = 'C:\path\to\your\service-account.json'
python main.py
```

Permanent environment variable (Windows): set it in System -> Environment Variables or use `setx`.

Security / git
- This repo includes a `.gitignore` that ignores `firebase_credentials.json` and common secret patterns. 
- A small example file `firebase_credentials.example.json` is included to show the expected filename (it contains no secrets).

