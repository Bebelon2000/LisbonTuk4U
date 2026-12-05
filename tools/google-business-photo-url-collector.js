/*
 * LisbonTuk4U - Google Business photo URL collector
 *
 * Use this in the browser console while the Google Business photo gallery is open.
 * It scrolls the visible gallery rail/grid, collects Google image URLs, copies a
 * JSON payload to the clipboard, and downloads the same payload as a .json file.
 */
(async () => {
  const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
  const urls = new Set();

  const normalizeGoogleImageUrl = (url) => {
    try {
      const parsed = new URL(url, location.href);
      if (!/^https?:$/.test(parsed.protocol)) return null;
      if (!/\.(googleusercontent|gstatic|google)\./i.test(parsed.hostname)) return null;

      let normalized = parsed.href;
      normalized = normalized.replace(/=w\d+(-h\d+)?(-[a-z0-9-]+)?$/i, "=s0");
      normalized = normalized.replace(/=s\d+(-[a-z0-9-]+)?$/i, "=s0");
      return normalized;
    } catch {
      return null;
    }
  };

  const collect = () => {
    for (const img of document.images) {
      for (const attr of ["currentSrc", "src"]) {
        const normalized = normalizeGoogleImageUrl(img[attr]);
        if (normalized) urls.add(normalized);
      }
      const srcset = img.getAttribute("srcset");
      if (srcset) {
        for (const candidate of srcset.split(",")) {
          const normalized = normalizeGoogleImageUrl(candidate.trim().split(/\s+/)[0]);
          if (normalized) urls.add(normalized);
        }
      }
    }
  };

  const scrollables = [...document.querySelectorAll("*")]
    .filter((el) => el.scrollHeight > el.clientHeight + 80)
    .sort((a, b) => b.scrollHeight - a.scrollHeight)
    .slice(0, 6);

  collect();

  for (let round = 0; round < 20; round += 1) {
    for (const el of scrollables) {
      el.scrollBy({ top: Math.max(280, el.clientHeight * 0.85), behavior: "instant" });
    }
    window.scrollBy({ top: 400, behavior: "instant" });
    await sleep(450);
    collect();
  }

  const payload = {
    source: location.href,
    collectedAt: new Date().toISOString(),
    count: urls.size,
    urls: [...urls],
  };

  const text = JSON.stringify(payload, null, 2);
  await navigator.clipboard.writeText(text).catch(() => {});

  const blob = new Blob([text], { type: "application/json" });
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = `lisbontuk4u-google-business-photo-urls-${new Date()
    .toISOString()
    .slice(0, 10)}.json`;
  document.body.append(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(link.href);

  console.log(`LisbonTuk4U: collected ${urls.size} image URLs.`);
  console.table([...urls].map((url, index) => ({ index: index + 1, url })));
})();
