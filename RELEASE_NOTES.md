# CardStudio Pro 2.0.0 — Final release

## New
- Professional workspace with two live side thumbnails, preview mode, canvas zoom and snap-to-grid.
- Named local project library, JSON import/export and project renaming.
- Layer locking, alignment controls and copy-side action.
- Six starter design choices plus blank canvas.
- Print preflight with actionable, element-specific advisories.
- Real artwork print-sheet preview; A2, A6 and B5 support.
- More defensive project and image import, export busy states, and restricted LAN access.

## Retained
- International and custom business-card dimensions, landscape/portrait, front/back design, editable fields and images, QR codes, 150/300/600 DPI PNG and physical-size RGB PDFs, duplex placement and crop marks.
- Virtual card QR opens the exact front and back PNG artwork, not a separate contact page. View, flip and download both sides on mobile.
- Static hosting support and optional local Python publishing server. No paid service, account or npm installation required.

## Validation
Chromium smoke test with inline application resources and a browser-storage shim: project naming/library, size selection, template selection, zoom, side switching, layer locking, preflight, 300 DPI dual PNG ZIP (90 x 54 mm -> 1063 x 638 px), 10-card A4 layout and two-page PDF dimensions, standalone virtual-card HTML and mobile-width side switching. No browser JavaScript errors during this test. JavaScript syntax and Python compilation also checked.

## Known limitations
- Local network access was blocked by the test environment; live server publishing, external hosting, real phone camera scans and physical duplex alignment need verification by the operator.
- The project library is browser-local, not cloud-synced. Large images can exceed storage limits; use JSON backups.
- PDFs are raster RGB, not vector/CMYK/PDF-X press masters. No bleed extension is provided; consult your printer for commercial-print requirements.
- Print capacity is calculated using a uniform grid, not arbitrary mixed rotation packing.
- QR codes contain a URL, not two high-resolution images. The destination must remain hosted and accessible to recipients.
- Local Python server is for trusted LAN testing only, not public internet deployment.
