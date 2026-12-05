# Google Business Photo Download Workflow

This workflow saves Google Business gallery photos as `.webp` files in:

`C:\Users\berna\Projetos\LisbonTuk4U\original_photos`

## 1. Open the Google Business gallery

Open Google and search for:

`lisbon tuk tuk - lisbontuk4u reviews`

Then open the LisbonTuk4U photo gallery, like in the reference screenshots.

## 2. Collect image URLs

With the gallery open:

1. Open DevTools with `F12`.
2. Go to the `Console` tab.
3. Paste the contents of `tools/google-business-photo-url-collector.js`.
4. Press `Enter`.

The browser downloads a JSON file and also copies the same JSON to the clipboard.

## 3. Download and convert to WebP

Run this from the project root, replacing the JSON path with the downloaded file:

```powershell
python tools/download_google_business_photos.py "$env:USERPROFILE\Downloads\lisbontuk4u-google-business-photo-urls-2026-05-26.json"
```

The script downloads every collected photo, converts it to `.webp`, and skips files
that already exist by content hash.

## Notes

- This workflow is additive. It does not delete or replace existing photos.
- If Google only loads a few images, scroll the gallery and run the collector again.
- The collector works best when the large preview image and thumbnail rail/grid are visible.
