# AgriPulse.app

AgriPulse.app is an installable, offline-first crop and soil advisory prototype.

## Deploy from a phone

1. Create a GitHub repository named `AgriPulse.app` (or another repository name you prefer).
2. Upload the contents of this folder to the repository root. Keep `api/index.py` inside the `api` folder.
3. Import the repository into Vercel and deploy using the default Python runtime.
4. Open the deployed HTTPS website once while connected to the internet. Wait for it to finish loading.
5. In Android Chrome, open the browser menu and choose **Install app** or **Add to Home screen**.
6. Open AgriPulse from its home-screen icon. After the first successful load, the core crop and soil tools are cached for offline use.

## Offline behavior

- The app shell, crop symptom checker, soil guidance, and language interface run in the browser.
- The first visit and installation require internet access.
- The service worker caches the app shell after a successful visit.
- Clearing browser storage or uninstalling the app removes the offline cache.
- This version does not send real SMS messages, access live weather, identify disease from photographs, or replace local agricultural expertise.

## Important limitations

The crop checker uses simple rules based on selected symptoms. Its match score is not a scientifically validated probability or confirmed diagnosis. Soil guidance is general and does not calculate fertilizer rates. Validate recommendations with local agricultural experts and soil-test results before making farm decisions.

## Files

- `api/index.py` — Flask app and embedded responsive web interface.
- `vercel.json` — Vercel Python function routing.
- `requirements.txt` — Python dependency.
