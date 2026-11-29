MY TRUCK TRIP — APPROVED EDITION 1.0

INSTALLATION (GitHub Pages, no paid subscription required)
1. Create a new public GitHub repository named my-truck-trip (not TESTO). If it already exists, use that repository.
2. Extract the ZIP. Upload all files from the extracted folder into the repository root; index.html must be at the root. Commit changes. Do NOT upload personal backups or records.
3. Settings > Pages > Build and deployment > Deploy from a branch > main > / (root) > Save.
4. Open the published Pages URL in iPhone Safari. Share > Add to Home Screen > Add. Enable Open as Web App if offered. Launch the icon.
5. Enable Settings > General > Keyboard > Enable Dictation if needed.

DAILY USE (only when safely parked)
Tap Voice entry, tap the text field and the keyboard microphone. Speak: First trip Balakong to Teluk Gong, second trip SMI to KHP, third trip KHP to Balakong, third trip count as two trips.
Stop dictation, tap Organize spoken trips, check the three review cards, then Confirm & save. The total is four counted trips. Manual entry is also available. For forgotten trips, tap Forgotten trip and choose a past date. Tap any report row to edit; delete is available while editing. Customer suggestions require confirmation. The month selector shows any month; search filters the screen, not exports. The seven-column report always includes the full selected month and its total. Use Share PDF / Share Excel and choose Mail or WhatsApp if installed. Otherwise download and attach manually. Copy or Share monthly total sends text only. Print invokes the device print dialog.

STORAGE AND LIMITATIONS
The app uses localStorage and service worker caching. No server stores your trip records. Start real records only after installation; browser and installed app storage may differ. Export JSON backups regularly. Restore replaces all records after confirmation; backups from the earlier unapproved prototype are not compatible. Clearing website data, losing the phone, or storage eviction may delete records. Offline requires initial online setup and successful caching. iPhone dictation may need internet depending on language/device. Voice interpretation is rule-based, not speaker identification or paid AI; review every company name and count. Direct PDF supports basic Latin characters (other scripts may be replaced); Excel and Print preserve Unicode. The seven columns match the requested structure; PDF styling is printer-friendly. No actual records are included in the app. Older entries append to the selected day; editing/deleting recomputes numbering. Date and month follow device local time.

TESTING
Run node test.cjs on a laptop if Node.js is installed. Core assertions passed; generated PDF visually inspected, XLSX ZIP and XML checked. Browser navigation was blocked in the development environment. iPhone dictation, app installation, offline caching, persistence, editing, backups, actual Excel opening, printing and sharing must still be checked on the device. Do not rely on it for official submissions until verified.
