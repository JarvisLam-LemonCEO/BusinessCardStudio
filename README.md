# CardStudio Pro — Business Card Designer v2.0.0

A static, browser-based business card editor. No account, paid API, npm install or database required. HTML, CSS and JavaScript are separate files. QR generation is bundled locally.

## Run locally (macOS / Windows / Linux)

1. Extract the ZIP file; keep all files and the `vendor` directory together.
2. Open `index.html` in a modern browser, or use a local server for more reliable storage and preview.
3. On macOS, open Terminal, navigate to the extracted folder, and run:

```bash
cd ~/Downloads/cardstudio
python3 server.py
```

On Windows, use `py server.py` instead if needed. Open **http://localhost:8000**. Stop the server with Ctrl+C. Python is optional if opening the HTML directly.

## Pro release highlights

- Updated responsive workspace with live front/back thumbnails and 50–200% zoom, fit, clean preview and optional 0.5 mm position snapping (hold Alt to bypass).
- Named project library, portable JSON backups, independent front/back editing and copy-side action. The active design autosaves; save to the library explicitly to keep a named snapshot. Library and active project share browser storage limits.
- Layer locking and edge/centre alignment, plus Executive, Editorial and Mono starter designs.
- Advisory print preflight: trim boundaries, 3 mm safe margin, small type, possible text clipping, image resolution, missing images, QR size and local destinations. Warnings are not a guarantee of print quality or public URL availability.
- Artwork-based print-sheet preview and expanded paper sizes (A2, A6 and B5 in addition to existing formats).
- LAN server now permits remote reads of published card HTML only. The editor and publishing API remain local. No public server authentication or production hosting is provided.
- Existing v1 JSON files can be imported. If using the same browser origin, the existing active design is loaded from the previous storage key; export a backup before upgrading. Imported projects receive a new library ID but retain their virtual-card filename and URL to preserve printed QR links.

## Features

- Front/back design, portrait/landscape, exact millimetre dimensions and custom sizes (20–300 mm).
- International and specialty sizes; templates, background colours, 3 mm safe-area guides.
- Name, company, position, phone, email, address, website, social media, custom text, QR codes, images and shapes.
- Drag to move; drag bottom-right handle to resize; exact positions and rotation in the inspector. Text labels, values, typography, alignment and contact vCard inclusion are customizable. Use layer controls to reorder, duplicate or delete. Undo/redo and keyboard nudging (Shift for larger steps).
- Automatic browser-local saving and editable JSON project import/export. Use Project > Save project for backups; clearing browser storage can delete the local copy. Storage availability depends on browser settings.
- PNG export for each side, both PNGs in a ZIP, two-page card-size PDF, and imposed print sheet PDF. Choose 150, 300 or 600 DPI. PNG includes density metadata. PDFs contain high-resolution RGB raster artwork, not editable/vector CMYK artwork.

## Virtual cards and QR codes — actual front and back artwork

The virtual card is a mobile-friendly viewer of the two original PNG images, not a reconstructed contact profile. Customers can flip between sides, download each image, or touch and hold an image to save it on compatible mobile browsers. Choose 150 or 300 DPI. The QR stores a short destination URL, not the image bytes (two full-resolution PNGs cannot reliably fit in a QR code).

### Test on your phone over Wi-Fi

1. Run `python3 server.py --lan` from this directory (Windows: `py server.py --lan`). Open **http://localhost:8000** on the same computer. The terminal prints a Wi-Fi cards folder URL, such as `http://192.168.1.10:8000/cards/`.
2. Open **Virtual card & QR**. Paste that Wi-Fi folder URL into Hosted cards folder. The app generates a unique HTML filename and QR destination. The editor also shows the suggested LAN URL when available.
3. Add a virtual QR to the front or back (the starter template already has one on the back). Finish the artwork. Existing virtual QR elements automatically use the current destination.
4. Reopen Virtual card & QR, preview both sides, and choose **Publish / update**. Confirm publication. The server stores a self-contained HTML file with both PNGs in `cards/`.
5. Scan the QR using a phone on the same Wi-Fi network. Keep the server running and allow local network access through your firewall. Guest Wi-Fi/client isolation may prevent access. If the computer IP changes, the QR may no longer work.

The local server is for trusted networks only, not public internet deployment. Only requests from the local editor on localhost can publish. The server needs no dependencies beyond Python 3. It binds to localhost by default; `--lan` enables network access. Do not port-forward the development server.

### Share with customers anywhere (static hosting)

1. Choose a public HTTPS folder on your host, such as `https://YOUR-NAME.github.io/YOUR-REPO/cards/`. Enter it before printing or exporting the finished artwork.
2. Add the virtual QR to your card if needed, then finish both sides. Choose **Download HTML card**.
3. Upload the generated `card-....html` file to exactly the hosted folder, preserving its filename. On GitHub Pages, commit it into the `cards/` directory of your published source. The file embeds both PNG images and all viewer CSS/JS; no additional files, database, or API are needed for the viewer.
4. Open the generated URL and scan the QR on a separate phone before printing. The app cannot upload to an external host without your action.

Updating the same filename updates what existing QR codes show. Choose **New link** to generate an independent destination instead. Do not change the hosted folder or filename after printing. Publication includes all visible artwork, including uploaded images and any personal information. Anyone with access to the link can save the images. Do not publish private content. Contact/vCard QR mode still works separately offline; custom URLs are also supported. The old `virtual.html` contact viewer is retained only for previously generated v1.0 links.

## Print

1. Export / Print > select a paper size (A4, A3, A5, US Letter, Legal, Tabloid), orientation, margin and gap. Auto orientation picks the greater count from the two paper orientations for a uniform grid of cards. It does not mix rotated cards on the same sheet.
2. The count and preview update using real millimetre dimensions. Example: 90 × 54 mm cards, A4 portrait, 7 mm margins and 2 mm gap: 2 columns × 5 rows = 10 cards per side.
3. Select front only, back only or duplex; choose the same long/short edge flip as your printer. Export the print sheet PDF or open it in the browser PDF viewer to print.
4. In the print dialog choose matching paper and **Actual size / 100%**, not Fit or Shrink. Test alignment before printing card stock; printer registration and nonprintable margins vary. Crop marks need nonzero margin and gap. This version exports trim-size artwork, without bleed or CMYK conversion; confirm requirements with commercial printers.

## Sizes

US/Canada 88.9 × 50.8; UK/Western Europe 85 × 55; Japan 91 × 55; Hong Kong/China/Singapore/Malaysia 90 × 54; Australia/NZ/Taiwan/Scandinavia 90 × 55; South Korea and many other markets 90 × 50; Iran 85 × 48; ID-1 85.6 × 53.98; A8 74 × 52; B8 88 × 62; C8 81 × 57; MOO 84 × 55; square and slim options. Regional sizes are common conventions, not mandatory universal standards. Use custom dimensions for other printer-specific formats.

References: https://www.vistaprint.com/hub/business-card-dimensions ; https://www.printplace.com/products/standard-business-cards ; https://www.recraft.ai/blog/business-card-size

## Files

- `index.html`, `style.css`, `app.js`: designer
- `image-card.js`: self-contained PNG viewer export and publication UI
- `server.py`: optional local publishing server
- `virtual.html`, `virtual.css`, `virtual.js`: legacy v1.0 contact viewer
- `vendor/qr.js`, `vendor/LICENSE`: bundled MIT-licensed QRCode for JavaScript (Kazuhiko Arase, adapted from qrcode-terminal)

## Validation

v1.1: JavaScript syntax checks; Chromium inline DOM test of both image downloads, mobile-sized front/back switching, HTML export, and QR decoding from the exported back PNG. US card images verified as 1050 x 600 px at 300 DPI. Network restrictions in the test environment prevented live HTTP server/phone testing; test local publishing and public deployment before printing. The existing v1.0 PDF/print functions are unchanged.
